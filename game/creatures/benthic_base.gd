@icon("res://editor/icons/fish.svg")
class_name BenthicBase
extends Creature
## Lớp trung gian cho mọi sinh vật di chuyển tại đáy, giáp xác, loài bò trườn


# ==============================================================================
# CONSTANTS
# ==============================================================================
#region Constants

# -- Hằng số liên quan đến thuật toán evaluate crowding --
## Yếu tố ngẫu nhiên trong thuật toán để trông tự nhiên hơn
const RANDOMNESS_WEIGHT: float = 0.3
## Trọng số của vị trí hiện tại
const CURRENT_POSITION_WEIGHT: float = 1.0
## Trọng số của vị trí kế tiếp
const NEXT_POSITION_WEIGHT: float = 0.5
## Trọng số của kích thước loài
const SIZE_WEIGHT: Vector2 = Vector2(0.4, 0.25)
## Kích thước làm chuẩn để đánh giá độ lớn của loài
const REF_SIZE: Vector2 = Vector2(30, 14)
## Trọng số cho độ dài cần di chuyển
const DISTANCE_WEIGHT: float = 0.03
## Trọng số cho độ dài có thể di chuyển thực tế
const FREE_DISTANCE_WEIGHT: float = 2.0

#endregion


# ==============================================================================
# @EXPORT GROUPS
# ==============================================================================
#region Export Parameters

@export_group("Locomotion Dynamics")
## Thời gian duy trì trạng thái di chuyển (giây: min, max)
@export var move_time: Vector2 = Vector2(1.0, 4.0)
## Thời gian duy trì trạng thái đứng yên (giây: min, max)
@export var idle_time: Vector2 = Vector2(1.0, 3.0)
## Tần số dao động nhấp nhô theo trục Y
@export var bob_speed: float = 4.0
## Biên độ nhấp nhô (px)
@export var bob_amount: float = 2.0

@export_group("AI Navigation & Crowding")
## Bán kính ảnh hưởng xung quanh cơ thể loài (px)
@export var crowd_radius: Vector2 = Vector2(50.0, 8.0)
## Nhìn trước 1 khoảng để đánh giá độ thông thoáng (px)
@export var look_ahead: float = 80.0
## Số làn độ sâu được bốc thăm đánh giá khi đổi hướng
@export var lane_samples: int = 4
## Tốc độ di chuyển làn dọc trục Y (px/s)
@export var lane_speed: float = 6.0

@export_subgroup("Obstacle Avoidance")
## Layer vật lý của vật cản bơi
@export_flags_2d_physics var crawl_obstacle_mask: int = 2

#endregion


# ==============================================================================
# RUNTIME STATE & CACHE
# ==============================================================================
#region Runtime State & Cache

# -- Runtime State --
var _dir: int = 1
var _moving: bool = false
var _timer: float = 0.0
var _lane_y: float
var _replans: int = 0
var _offset: float
var _base_y: float
var _bob_time: float = 0.0

#endregion


# ==============================================================================
# LIFECYCLE
# ==============================================================================
#region Lifecycle Methods

func _ready() -> void:
	_offset = -frame_size.y / 2.0
	sprite.offset.y = _offset
	
	if animation_names.is_empty():
		animation_names = ["move", "idle"]
	super()
	build_shape_query(crawl_obstacle_mask)
	
	_base_y = randf_range(FLOOR_Y_POSITION + bob_amount, FLOOR_Y_END - bob_amount)
	_lane_y = _base_y
	position.y = _base_y
	if position.x == 0.0 or is_blocked(position):
		position.x = _rand_free_x()
	
	_switch_state()
	_join_floor_sort.call_deferred()


## Chọn một vị trí ngẫu nhiên theo trục X khi bắt đầu
func _rand_free_x() -> float:
	var try_time: int = 30
	for i in try_time:
		var x: float = randf_range(area.position.x + RAND_OFFSET.x, area.end.x - RAND_OFFSET.x)
		if not is_blocked(Vector2(x, position.y)):
			return x
	# Nudge nhẹ từ vị trí hiện tại nếu vẫn bị kẹt
	for offset_x in [-20.0, 20.0, -40.0, 40.0, -60.0, 60.0]:
		var test_x: float = clampf(position.x + offset_x, area.position.x + RAND_OFFSET.x, area.end.x - RAND_OFFSET.x)
		if not is_blocked(Vector2(test_x, position.y)):
			return test_x
	return area.get_center().x


## Nạp creature vào group để sort theo trục Y
func _join_floor_sort() -> void:
	var floor_node: Node = get_tree().get_first_node_in_group("floor_sort")
	if floor_node and get_parent() != floor_node:
		reparent(floor_node)


func _process(delta: float) -> void:
	_timer -= delta
	if _timer <= 0.0:
		_switch_state()
		
	if not _moving:
		play_animation("idle")
		return
		
	var step_x: float = _dir * speed * delta
	var probe: float = _dir * frame_size.x * 0.4
	var stuck: bool = is_blocked(position)
	var blocked: bool = (
		not stuck
		and is_blocked(position + Vector2(step_x + probe, 0))
	)
	
	if not blocked:
		position.x += step_x
		_replans = 0
	elif is_equal_approx(_lane_y, _base_y):
		_replans += 1
		if _replans > 3:
			_replans = 0
			_dir = -_dir
			_moving = false
			_timer = randf_range(idle_time.x, idle_time.y)
			return
		_plan_move()
	
	_lane_y = move_toward(_lane_y, _base_y, lane_speed * delta)
	_bob_time += delta
	position.y = _lane_y + sin(_bob_time * bob_speed) * bob_amount
	
	if position.x < area.position.x or position.x > area.end.x:
		_dir = -_dir
		position.x = clampf(position.x, area.position.x, area.end.x)
	
	play_animation("move")


## Thực hiện animation: tự động lật gương flip_h theo hướng Ox (trừ hoạt ảnh wave)
func play_animation(animation: String) -> void:
	if animation == "wave":
		sprite.flip_h = false
	else:
		sprite.flip_h = (_dir < 0)
	super(animation)
	
#endregion

# ==============================================================================
# LOCOMOTION & AI NAVIGATION
# ==============================================================================
#region Locomotion & AI NAVIGATION

## Khởi đầu với vị trí ngẫu nhiên
func _switch_state() -> void:
	_moving = not _moving
	
	if _moving:
		_plan_move()
		
	var time_range: Vector2 = move_time if _moving else idle_time
	_timer = randf_range(time_range.x, time_range.y)


## Lên kế hoạch di chuyển
func _plan_move() -> bool:
	var best_score: float = INF
	var creatures = get_tree().get_nodes_in_group("creatures")
	var is_stuck: bool = is_blocked(position)
	
	for i in lane_samples:
		var y: float = (
			_lane_y 
			if i == 0
			else randf_range(FLOOR_Y_POSITION + bob_amount, FLOOR_Y_END - bob_amount)
		)
		
		# Nếu đang bị dính vật cản sẵn thì không để việc kiểm tra đường dọc chặn hết các làn
		if not is_stuck and is_path_blocked(
			Vector2(position.x, y),
			Vector2(position.x, _lane_y)
		):
			continue
		
		for side in [-1, 1]:
			var score: float = _side_score(side, y, creatures) + absf(y - _lane_y) * DISTANCE_WEIGHT
			if score < best_score:
				best_score = score
				_dir = side
				_base_y = y
				
	if best_score == INF:
		_dir = -_dir
		return false
	return true


## Tính điểm một phía của sinh vật
func _side_score(side: int, y: float, creatures: Array[Node]) -> float:
	var focus_point: Vector2 = Vector2(position.x + side * look_ahead, y)
	focus_point.x = clampf(focus_point.x, area.position.x, area.end.x)
	var score: float = _evaluate_crowding(focus_point, creatures) + randf() * RANDOMNESS_WEIGHT
	var reach: float = maxf(1.0, look_ahead - frame_size.x * 0.4)
	score += FREE_DISTANCE_WEIGHT * (1.0 - _free_distance(side, y) / reach)
	return score
	
	
## Tìm Khoảnh trống phía trước của sinh vật
func _free_distance(side: int, y: float) -> float:
	var start: float = frame_size.x * 0.4
	var distance: float = start
	var step: float = maxf(1.0, path_step)
	while distance <= look_ahead:
		var step_point: Vector2 = Vector2(position.x + side * distance, y)
		if is_blocked(step_point):
			return distance - start
		distance += step
	return look_ahead - start
	

## Đo lường mức độ đông đúc xung quanh 1 điểm
func _evaluate_crowding(point: Vector2, creatures: Array[Node]) -> float:
	var total: float = 0.0
	for other in creatures:
		if (
			other == self 
			or not other is BenthicBase
			or not other.is_node_ready()
		):
			continue
			
		var other_size: Vector2 = (
			other.body_size
			if other.body_size != Vector2.ZERO
			else Vector2(other.frame_size)
		)
		var size_ratio: Vector2 = other_size / REF_SIZE
		var radius: Vector2 = crowd_radius * (
			Vector2.ONE + SIZE_WEIGHT * (size_ratio - Vector2.ONE)
		)
		
		
		var dist_now: Vector2 = (other.position - point) / radius
		if dist_now.length_squared() < 1.0:
			total += CURRENT_POSITION_WEIGHT * (1.0 - dist_now.length())
	
		if other._moving:
			var ahead: Vector2 = other.position + Vector2(other._dir * look_ahead, 0)
			var	dist_next: Vector2 = (ahead - point) / radius
			if dist_next.length_squared() < 1.0:
				total += NEXT_POSITION_WEIGHT * (1.0 - dist_next.length())
	return total
	
#endregion
