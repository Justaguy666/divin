#@icon("res://editor/icons/fish.svg")
#class_name SessileBase
#extends Creature
### Subclass đại diện cho các loài bám đáy cố định.
#
#
## ==============================================================================
## CONSTANTS
## ==============================================================================
##region Constants
#
### Tỷ lệ flip H
#const FLIP_H_CHANCE: float = 0.5
#
##endregion
#
#
## ==============================================================================
## @EXPORT GROUPS
## ==============================================================================
##region Export Parameters
#
#@export_group("Anchor & Placement")
### Ngẫu nhiên lật ngược trái/phải sprite khi sinh ra để tạo ra sự tự nhiên
#@export var random_flip_h: bool = true
#
#@export_group("Current Sway Dynamics")
### Bật hiệu ứng đong đưa theo mặt nước
#@export var enable_sway: bool = true
### Biên độ đung đưa tối đa (deg)
#@export var sway_ampitude_deg: float = 3.5
### Tần số / tốc độ nhịp đung đưa (chu kỳ/s)
#@export var sway_frequency: float = 1.2
#
#@export_subgroup("Reaction & Retraction")
### Có thể phản ứng co rút khi bị chạm vào không
#@export var can_retract: bool = false
### Thời gian trở lại bình thường sau co rút
#@export var retract_duration: float = 2.5
### Layer vật lý của các sinh vật
#@export_flags_2d_physics var creature_obstacle_mask = 8
#
##endregion
#
#
## ==============================================================================
## RUNTIME STATE & CACHE
## ==============================================================================
##region Runtime State & Cache
#
### Đường dẫn tới Marker đã bám
#var attached_marker_path: NodePath = ^""
### Độ lệch so với tâm Marker
#var cluster_offset: Vector2 = Vector2.ZERO
### Đánh dấu đã được đặt chưa
#var is_placed: bool = false
#
#var _sway_time: float = 0.0
#var _sway_phase: float = 0.0
#var _base_rotation: float = 0.0
#var _is_retracted: bool = false
#var _retract_timer: float = 0.0
#
##endregion
#
#
## ==============================================================================
## LIFECYCLE
## ==============================================================================
##region Lifecycle Methods
#
#func _ready() -> void:
	#add_to_group("sessile_creatures")
	#if animation_names.is_empty():
		#animation_names = ["idle"]
	#speed = 0.0
	#super()
		#
	#_sway_phase = randf_range(0.0, TAU)
	#_base_rotation = sprite.rotation
	#
	## Nếu đã được load từ file save -> Đặt tại vị trí cũ
	#if is_placed:
		#_apply_saved_placement()
	#else:
		## Con mới được thả vào lần đầu
		#_find_and_attach_to_best_anchor()
		#
	#play_animation("idle")
	#if can_retract:
		#_setup_retraction_detection()
#
#
#func _process(delta: float) -> void:
	#pass
#
##endregion
#
## ==============================================================================
## INTERACTION & RETRACTION
## ==============================================================================
##region Interaction & Retraction
#
#
#
##endregion
