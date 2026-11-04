@icon("res://editor/icons/fish.svg")
class_name Creature
extends Node2D


## Vùng lùi spawn random của các loài (x, y)
const RAND_OFFSET: Vector2 = Vector2(16, 16)
## Gia tốc: (gia tốc dừng, gia tốc di chuyển)
const ACCELERATION: Dictionary[String, float] = {
	"stop": 1.5,
	"move": 2.5,
}

# -- Hằng số định vị sàn --
## Vùng mép trên mặt sàn (px)
const FLOOR_Y_POSITION: float = 268.0
## Chiều sâu của sàn (px)
const FLOOR_HEIGHT: float = 16.0
## Vùng mép dưới của mặt sàn (px)
const FLOOR_Y_END: float = 283.0

## Sheet ảnh: Mỗi hàng là một animation, mỗi cột là một frame
@export var sheet: Texture2D
@export var frame_size: Vector2i = Vector2i(32, 28)
## Tỉ lệ vùng Body so với phần thân thật (phần có pixel)
@export var body_fill: Vector2 = Vector2(0.8, 0.6)
## Tên animation theo thứ tự hàng trong sheet
@export var animation_names: PackedStringArray = []
@export var frames_per_animation: int = 4
@export var animation_fps: float = 8.0
## Tốc độ di chuyển (px/s)
@export var speed: float = 20.0
## Vùng được phép hoạt động trong bể (theo khung gốc 640 px)
@export var area: Rect2 = Rect2(0, 0, 640, 280)
## Giãn vùng hoạt động theo chiều ngang khi màn hình rộng hơn khung gốc
## (vd. điện thoại 20:9, cửa sổ maximize) để sinh vật dùng hết phần bể đang thấy
@export var fit_screen_width: bool = true

@export_group("AI Navigation & Crowding")
## Bước nhảy ray-marching để kiểm tra đường đi (px)
@export var path_step: float = 2.0

@export_group("Animation Tuning")
## Tỷ lệ tốc độ quạt vây (min, max)
@export var speed_scale: Vector2 = Vector2(0.4, 1.5)

@onready var sprite: AnimatedSprite2D = $Sprite

## Kích thước thân thật (phần có pixel của frame đầu tiên), đo trong _build_body()
var body_size: Vector2 = Vector2.ZERO

## Shape dùng để phát hiện va chạm
var box_shape: RectangleShape2D
## Query phát hiện va chạm
var shape_query: PhysicsShapeQueryParameters2D

## area gốc trong Inspector, dùng để tính lại khi cửa sổ đổi kích thước
var _base_area: Rect2


func _ready() -> void:
	_base_area = area
	if fit_screen_width:
		get_viewport().size_changed.connect(_fit_area_to_screen)
		_fit_area_to_screen()
	sprite.sprite_frames = _build_frames()
	add_to_group("creatures")
	_build_body()


## Camera đứng giữa khung gốc, phần màn rộng thêm chia đều hai bên
## -> nới area ra mỗi bên đúng một nửa phần rộng thêm
func _fit_area_to_screen() -> void:
	var base_width: float = ProjectSettings.get_setting("display/window/size/viewport_width")
	var extra: float = maxf(0.0, get_viewport_rect().size.x - base_width) / 2.0
	area.position.x = _base_area.position.x - extra
	area.size.x = _base_area.size.x + extra * 2.0


## Đo thân thật và tạo vùng thân (Area2D, layer 4)
func _build_body() -> void:
	if not sheet:
		return
	
	# Đo phần không trong suốt của frame đầu tiên trong sheet
	var frame_image: Image = (
		sheet.get_image()
			 .get_region(Rect2i(Vector2i.ZERO, frame_size))
	)
	var used: Rect2i = frame_image.get_used_rect()
	body_size = Vector2(used.size)
	
	var rect: RectangleShape2D = RectangleShape2D.new()
	rect.size = body_size * body_fill
	
	var shape: CollisionShape2D = CollisionShape2D.new()
	shape.shape = rect
	var used_center: Vector2 = Vector2(used.position) + body_size / 2.0
	shape.position = sprite.offset + used_center - Vector2(frame_size) / 2.0
	
	var body: Area2D = Area2D.new()
	body.name = "Body"
	body.collision_layer = 8 # (2^(4-1))
	body.collision_mask = 0
	body.monitoring = false # không cần đi tìm
	body.add_child(shape)
	add_child(body)


## Cắt sheet thành các frame và gom thành SpriteFrames
func _build_frames() -> SpriteFrames:
	var sf: SpriteFrames = SpriteFrames.new()
	sf.remove_animation("default")
	for row in animation_names.size():
		var animation: String = animation_names[row]
		sf.add_animation(animation)
		sf.set_animation_speed(animation, animation_fps)
		for col in frames_per_animation:
			var texture: AtlasTexture = AtlasTexture.new()
			texture.atlas = sheet
			texture.region = Rect2(
				col * frame_size.x, row * frame_size.y,
				frame_size.x, frame_size.y
			)
			sf.add_frame(animation, texture)
	return sf


## Xây dựng collision query
func build_shape_query(collision_mask: int) -> void:
	box_shape = RectangleShape2D.new()
	box_shape.size = body_size if body_size != Vector2.ZERO else Vector2(frame_size)
	shape_query = PhysicsShapeQueryParameters2D.new()
	shape_query.shape = box_shape
	shape_query.collision_mask = collision_mask


## Kiểm tra xem có vật nào collision tại điểm không
func is_blocked(local_point: Vector2) -> bool:
	if not shape_query:
		return false
	shape_query.transform = Transform2D(0.0, get_parent().to_global(local_point))
	return not get_world_2d().direct_space_state.intersect_shape(shape_query, 1).is_empty()


## Kiểm tra xem có vật nào collision trên đường không
func is_path_blocked(from: Vector2, to: Vector2) -> bool:
	var step: float = maxf(1.0, path_step)
	var step_nums: int = maxi(1, ceili(from.distance_to(to) / step))
	for k in range(1, step_nums + 1):
		if is_blocked(from.lerp(to, float(k) / step_nums)):
			return true
	return false


## Thực hiện animation
func play_animation(animation: String) -> void:
	if sprite.animation == animation and sprite.is_playing():
		return
		
	var f: int = sprite.frame
	sprite.play(animation)
	sprite.frame = f
