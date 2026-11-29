-- Build kp_<name>.aseprite from each installed koi pond sheet: one frame per cell, 0.12 s, one tag per row (swim|move / idle /
-- wave), then verify every pixel against the PNG.  Run with the Aseprite MCP run_lua_script tool (29 Nov 2026: 30 files, 0 mismatches).
local D = 'E:\\GameDev\\Games\\Godot\\divin\\assets\\creatures\\freshwater\\koi_pond\\'
local PRE = 'kp_'
local L = {
 {'asagi','swim',56,24,1},{'black_moor','swim',48,32,1},{'butterfly_koi','swim',64,28,1},{'comet_goldfish','swim',46,24,1},
 {'dark_chub','swim',48,16,1},{'dojo_loach','swim',46,10,1},{'japanese_bitterling','swim',40,18,1},{'japanese_catfish','swim',60,14,1},
 {'japanese_crayfish','move',32,14,2},{'japanese_dace','swim',48,14,1},{'japanese_pond_turtle','move',40,16,2},{'kohaku','swim',56,24,1},
 {'lake_prawn','move',40,14,2},{'mystery_snail','move',24,22,2},{'oranda','swim',48,32,1},{'orange_medaka','swim',30,10,1},
 {'pearlscale','swim',48,32,1},{'ranchu','swim',48,32,1},{'rhinogobius','swim',40,12,1},{'ryukin','swim',48,32,1},
 {'sawagani','move',28,14,3},{'semisulcospira','move',18,20,2},{'showa','swim',56,24,1},{'shubunkin','swim',50,24,1},
 {'taisho_sanke','swim',56,24,1},{'tamoroko','swim',40,12,1},{'white_spotted_char','swim',52,18,1},{'wild_carp','swim',60,24,1},
 {'yamabuki_ogon','swim',56,24,1},{'yamame','swim',50,18,1} }
local total = 0
for _, e in ipairs(L) do
  local name, kind, w, h, rows = e[1], e[2], e[3], e[4], e[5]
  local TAGS = {kind, 'idle', 'wave'}
  local sheet = Image{fromFile = D .. PRE .. name .. '_' .. kind .. '_' .. w .. 'x' .. h .. '_4f.png'}
  local spr = Sprite(w, h, ColorMode.RGB); spr.layers[1].name = 'Layer 1'
  local n = rows * 4
  for i = 2, n do spr:newEmptyFrame() end
  local lay = spr.layers[1]
  for i = 1, n do
    local r, c = (i - 1) // 4, (i - 1) % 4
    local img = Image(w, h, ColorMode.RGB); img:drawImage(sheet, Point(-c * w, -r * h))
    spr:newCel(lay, spr.frames[i], img, Point(0, 0)); spr.frames[i].duration = 0.12
  end
  for r = 1, rows do local t = spr:newTag((r - 1) * 4 + 1, r * 4); t.name = TAGS[r] end
  local bad = 0
  for i = 1, n do
    local r, c = (i - 1) // 4, (i - 1) % 4
    local cel = lay:cel(i)
    for y = 0, h - 1 do for x = 0, w - 1 do
      local a = sheet:getPixel(c * w + x, r * h + y); local b = 0
      if cel then
        local cx, cy = x - cel.position.x, y - cel.position.y
        if cx >= 0 and cy >= 0 and cx < cel.image.width and cy < cel.image.height then b = cel.image:getPixel(cx, cy) end
      end
      if not (app.pixelColor.rgbaA(a) == 0 and app.pixelColor.rgbaA(b) == 0) and a ~= b then bad = bad + 1 end
    end end
  end
  spr:saveAs(D .. PRE .. name .. '.aseprite'); spr:close()
  total = total + bad
  if bad > 0 then print(name, 'mismatches', bad) end
end
print('done', #L, 'total mismatches', total)
