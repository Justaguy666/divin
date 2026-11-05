-- Rebuild <prefix>_<name>.aseprite from an installed sheet: one frame per cell, 0.12 s, one tag per row
-- (move / idle / wave), then verify every pixel against the PNG.
-- Run with the Aseprite MCP run_lua_script tool after editing the list below (dir, name, kind, w, h, rows).
local D = 'E:\\GameDev\\Games\\Godot\\divin\\assets\\creatures\\freshwater\\clear_spring\\'
local PRE = 'cs_'
local L = { {'pantanal_crab', 'move', 38, 20, 3} }
local TAGS = {'move', 'idle', 'wave'}
for _, e in ipairs(L) do
  local name, kind, w, h, rows = e[1], e[2], e[3], e[4], e[5]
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
  print(name, n, 'frames, mismatches', bad)
end
