@icon("res://editor/icons/fish.svg")
class_name CrabScurrier
extends BenthicBase
## Subclass dành cho các loài cua và giáp xác bò ngang nhìn trực diện.


# ==============================================================================
# @EXPORT GROUPS
# ==============================================================================
#region Export Parameters

@export_group("Crab Signature Behaviors")
## Xác suất giơ càng múa khi chuyển sang trạng thái đứng yên
@export var wave_chance: float = 0.4
## Thời gian mỗi lần giơ càng múa (giây: min, max)
@export var wave_time: Vector2 = Vector2(1.5, 3.5)

#endregion


# ==============================================================================
# RUNTIME STATE
# ==============================================================================
#region Runtime State

## Cua có đang trong trạng thái vẫy càng không
var _is_waving: bool = false

#endregion


# ==============================================================================
# LIFECYCLE & OVERRIDES
# ==============================================================================
#region Overrides

func _ready() -> void:
	# Cua có các đợt chạy ngắn và dứt khoát hơn tôm cá
	move_time = Vector2(0.8, 2.2)
	idle_time = Vector2(1.2, 3.0)
	bob_amount = 0.0 # Cua bò phẳng trên cát, mai giữ thăng bằng
	
	# Mặc định cấu trúc 3 hàng tinh gọn cho CrabScurrier: move, idle, wave
	if animation_names.is_empty():
		animation_names = ["move", "idle", "wave"]
	
	# Gọi lớp cha BenthicBase để nạp va chạm sàn đáy
	super()


## Ghi đè thực hiện hoạt ảnh: hỗ trợ sheet 3 hàng dùng chung và lật gương flip_h
func play_animation(animation: String) -> void:
	# Cua nhìn trực diện: tự động lật gương theo hướng bò trái / phải
	if _moving:
		sprite.flip_h = (_dir < 0)
	
	# Nếu BenthicBase gọi move_R/move_L hoặc idle_R/idle_L mà sheet dùng chung
	if not sprite.sprite_frames.has_animation(animation):
		var base_anim: String = animation.trim_suffix("_R").trim_suffix("_L")
		if sprite.sprite_frames.has_animation(base_anim):
			animation = base_anim
	
	super(animation)


## Ghi đè chuyển đổi trạng thái: bổ sung hành vi múa càng
func _switch_state() -> void:
	# Nếu vừa múa xong, chuyển sang đi hoặc đứng bình thường
	_is_waving = false
	
	super()
	
	# Khi vừa chuyển sang đứng yên (idle), tung xúc xắc xem có múa càng không
	if not _moving and randf() < wave_chance:
		_is_waving = true
		_timer = randf_range(wave_time.x, wave_time.y)


func _process(delta: float) -> void:
	# Nếu đang trong trạng thái múa càng: đếm ngược và phát animation múa
	if _is_waving:
		_timer -= delta
		if _timer <= 0.0:
			_switch_state()
		
		var side: String = "R" if _dir > 0 else "L"
		_play_display_animation(side)
		return
	
	# Nếu không múa, chạy logic di chuyển của BenthicBase
	super(delta)


## Phát hoạt ảnh múa càng (nếu spritesheet có vẽ hàng wave)
## Nếu sheet chỉ có 4 hàng chuẩn thì tự động lùi về idle an toàn
func _play_display_animation(side: String) -> void:
	# Hoạt ảnh múa càng nhìn trực diện đối xứng qua trục thân
	sprite.flip_h = false
	if sprite.sprite_frames.has_animation("wave"):
		play_animation("wave")
	else:
		play_animation("idle")
		
#endregion
