shader_type canvas_item;
render_mode blend_mix;

varying vec4 modulate_color;

// Độ sắc nét của pixel bên trong:
// 0.0 = mượt mà toàn diện (dễ gây mờ chi tiết 1px)
// 0.65 = cân bằng hoàn hảo (ruột sắc nét nguyên khối, chỉ làm dịu viền ngoài)
// 1.0 = sắc nét tuyệt đối như Nearest
uniform float sharpness : hint_range(0.0, 1.0) = 0.65;

void vertex() {
    modulate_color = COLOR;
}

void fragment() {
    vec2 tex_size = vec2(textureSize(TEXTURE, 0));
    vec2 pixel = UV * tex_size;
    vec2 seam = floor(pixel + 0.5);
    // Thu hẹp dải nội suy để các chi tiết nhỏ 1px không bị lem màu vào nhau
    vec2 duv = fwidth(pixel) * max(0.05, 1.0 - sharpness * 0.85);
    vec2 uv_aa = (seam + clamp((pixel - seam) / max(duv, vec2(1e-5)), -0.5, 0.5)) / tex_size;
    COLOR = texture(TEXTURE, uv_aa) * modulate_color;
}
