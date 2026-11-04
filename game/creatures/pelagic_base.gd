@icon("res://editor/icons/fish.svg")
class_name PelagicBase
extends Creature
## Lớp trung gian cho mọi sinh vật bơi tự do trong nước


# ==============================================================================
# CONSTANTS
# ==============================================================================
#region Constants

# -- Các ngưỡng để kích hoạt --
## Khoảng cách di chuyển tối thiểu để bắt đầu move -> tránh move nhiều
const ARRIVAL_THRESHOLD_SQUARED: float = 9.0
## Ngưỡng vẫn tốc X để cập nhật hướng nhìn (Ox)
const FACING_DIRECTION_THRESHOLD: float = 2.0
## Ngưỡng độ dài để cập nhật hướng lên xuống (Oy)
const MIN_VELOCITY_LENGTH_SQUARED: float = 1.0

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

#endregion


# ==============================================================================
# @EXPORT GROUPS
# ==============================================================================
#region Export Parameters

@export_group("Locomotion Dynamics")
## Ngưỡng góc nghiêng để đổi animation thành bơi nghiêng
@export var tilt_threshold: float = 0.2
## Thời gian nghỉ giữa các lần di chuyển (giây: min, max)
@export var rest_time: Vector2 = Vector2(0.3, 1.5)

@export_group("AI Navigation & Crowding")
## Số điểm đích tiềm năng được đánh giá mỗi lần chọn đường
@export var target_samples: int = 6
## Bán kính ảnh hưởng xung quanh cơ thể loài (px)
@export var crowd_radius: Vector2 = Vector2(60.0, 60.0)
## Độ lệch Y tối đa mỗi lần đổi hướng
@export var vertical_wander: float = 35.0

@export_subgroup("Obstacle Avoidance")
## Layer vật lý của vật cản bơi
@export_flags_2d_physics var swim_obstacle_mask: int = 16

#endregion


# ==============================================================================
# RUNTIME STATE & CACHE
# ==============================================================================
#region Runtime State & Cache

# -- Runtime State --
var _target: Vector2
var _velocity: Vector2 = Vector2.ZERO
var _rest_time: float = 0.0
var _facing_right: bool = true

#endregion


# ==============================================================================
# LIFECYCLE
# ==============================================================================
#region Lifecycle Methods

func _ready() -> void:
	if animation_names.is_empty():
		animation_names = [
			"E", "SE", "SW", 
			"W", "NW", "NE"
		]
	super()
	
	build_shape_query(swim_obstacle_mask)
	position = _rand_position()
	_pick_target()


## Khởi đầu với vị trí ngẫu nhiên
func _rand_position() -> Vector2:
	var default_pos = area.get_center()
	var try_times: int = 20
	for i in try_times:
		var point: Vector2 = Vector2(
			randf_range(area.position.x + RAND_OFFSET.x, area.end.x - RAND_OFFSET.x),
			randf_range(area.position.y + RAND_OFFSET.y, area.end.y - RAND_OFFSET.y)
		)
		if not is_blocked(point):
			return point
	return default_pos


func _process(delta: float) -> void:
	_tick_locomotion(delta)
	position += _velocity * delta
	position.x = clampf(position.x, area.position.x, area.end.x)
	position.y = clampf(position.y, area.position.y, area.end.y)
	_update_animation()
	
#endregion

# ==============================================================================
# LOCOMOTION & AI NAVIGATION
# ==============================================================================
#region Locomotion & AI NAVIGATION

## Xử lý sự kiện đếm ngược thời gian
func _tick_locomotion(delta) -> void:
	if _rest_time > 0.0:
		_rest_time -= delta
		_velocity = _velocity.move_toward(
			Vector2.ZERO, 
			speed * ACCELERATION["stop"] * delta
		)
	else:
		var to_target: Vector2 = _target - position
		if to_target.length_squared() < ARRIVAL_THRESHOLD_SQUARED:
			_rest_time = randf_range(rest_time.x, rest_time.y)
			_pick_target()
		else:
			_velocity = _velocity.move_toward(
				to_target.normalized() * speed,
				speed * ACCELERATION["move"] * delta
			)


func _update_animation() -> void:
	sprite.speed_scale = clampf(
		_velocity.length() / speed, 
		speed_scale.x, speed_scale.y
	)
	
	if absf(_velocity.x) > FACING_DIRECTION_THRESHOLD:
		_facing_right = _velocity.x > 0.0
	
	# Tính góc nghiêng
	var dir_y: float = ( 
		_velocity.normalized().y 
		if _velocity.length_squared() > MIN_VELOCITY_LENGTH_SQUARED
		else 0.0
	)
	
	var anim: String
	if dir_y > tilt_threshold:
		anim = "SE" if _facing_right else "SW"
	elif dir_y < -tilt_threshold:
		anim = "NE" if _facing_right else "NW"
	else:
		anim = "E" if _facing_right else "W"
	play_animation(anim)


## Chọn vị trí sẽ di chuyển tới tiếp theo
func _pick_target() -> void:
	var best: Vector2 = position
	var best_score: float = INF
	var creatures = get_tree().get_nodes_in_group("creatures")
	for i in target_samples:
		var candidate: Vector2 = _generate_target_candidate()
		
		if is_blocked(candidate) or is_path_blocked(position, candidate):
			continue
		
		var score: float = _evaluate_crowding(candidate, creatures) + randf() * RANDOMNESS_WEIGHT
		if score < best_score:
			best_score = score
			best = candidate
	_target = best
	

## Chọn điểm ứng viên để đánh giá
func _generate_target_candidate() -> Vector2:
	return Vector2(
		randf_range(area.position.x, area.end.x),
		clampf(
			position.y + randf_range(-vertical_wander, vertical_wander), 
			area.position.y,
			area.end.y
		)
	)
	

## Đo lường mức độ đông đúc xung quanh 1 điểm
func _evaluate_crowding(point: Vector2, creatures: Array[Node]) -> float:
	var total: float = 0.0
	for other in creatures:
		if (
			other == self 
			or not other is PelagicBase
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
	
		var	dist_next: Vector2 = (other._target - point) / radius
		if dist_next.length_squared() < 1.0:
			total += NEXT_POSITION_WEIGHT * (1.0 - dist_next.length())
	
	return total
	
#endregion
