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
		play_animation("wave")
		return
	
	# Nếu không múa, chạy logic di chuyển của BenthicBase
	super(delta)
		
#endregion
