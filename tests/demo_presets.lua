-- Renders para escuchar presets (tandas). Corre en un REAPER PROPIO: tests/demo_presets.sh (nunca -nonewinst).
-- tests/out/demo.txt: línea 1 = carpeta de salida; luego "N|fuente|nombre" (N = número de preset, 0 = seca;
-- fuente = archivo de tests/signals sin .wav; "a+b" = a pasa por el FX, b suena seca en otra pista). FX: tests/out/fx.txt.
-- Inserto: el FX va en la pista. Envío (Uso = Envío tras cargar el preset): la pista suena seca y manda a un bus con
-- el FX a -8 dB, como en una mezcla.
local ROOT = debug.getinfo(1, "S").source:match("^@(.*)/[^/]*$")
local OUT = ROOT .. "/out"
local function rd(f) local h = io.open(OUT .. "/" .. f); local t = h:read("a"); h:close(); return t end
local FX = rd("fx.txt"):match("[^\n]+")
local lines = {}; for l in rd("demo.txt"):gmatch("[^\n]+") do lines[#lines + 1] = l end
local DIR = table.remove(lines, 1); os.execute('mkdir -p "' .. DIR .. '"')
local logf = io.open(OUT .. "/demo_log.txt", "w")
reaper.Main_OnCommand(40859, 0)
reaper.GetSetProjectInfo(0, "PROJECT_SRATE", 48000, true); reaper.GetSetProjectInfo(0, "PROJECT_SRATE_USE", 1, true)
reaper.SetCurrentBPM(0, tonumber(os.getenv("NUBE_BPM") or "150"), false)
for _, l in ipairs(lines) do
  local n, src, name = l:match("^(%d+)|([^|]+)|(.+)$"); n = tonumber(n)
  local main, bg = src:match("^([^+]+)%+?(.*)$")
  while reaper.CountTracks(0) > 0 do reaper.DeleteTrack(reaper.GetTrack(0, 0)) end
  local function track_with(i, f)
    reaper.InsertTrackAtIndex(i, false); local t = reaper.GetTrack(0, i)
    local item = reaper.AddMediaItemToTrack(t); local take = reaper.AddTakeToMediaItem(item)
    local s = reaper.PCM_Source_CreateFromFile(ROOT .. "/signals/" .. f .. ".wav"); reaper.SetMediaItemTake_Source(take, s)
    reaper.SetMediaItemInfo_Value(item, "D_LENGTH", (reaper.GetMediaSourceLength(s))); reaper.UpdateItemInProject(item)
    return t
  end
  local tr = track_with(0, main)
  if bg ~= "" then track_with(1, bg) end
  local how = "seca"
  if n > 0 then
    local fx = reaper.TrackFX_AddByName(tr, FX, false, -1)
    reaper.TrackFX_SetParam(tr, fx, 20, n)
    if math.abs(reaper.TrackFX_GetParam(tr, fx, 18) - 1) < 0.5 then   -- envío (Paralelo = 2 queda en la pista): el FX pasa a un bus
      reaper.TrackFX_Delete(tr, fx)
      reaper.InsertTrackAtIndex(reaper.CountTracks(0), false); local bus = reaper.GetTrack(0, reaper.CountTracks(0) - 1)
      local b = reaper.TrackFX_AddByName(bus, FX, false, -1); reaper.TrackFX_SetParam(bus, b, 20, n)
      local snd = reaper.CreateTrackSend(tr, bus); reaper.SetTrackSendInfo_Value(tr, 0, snd, "D_VOL", 10 ^ (-8 / 20))
      how = "envio -8 dB"
    else how = "inserto" end
  end
  local file = name:gsub("/", "-")
  os.remove(DIR .. "/" .. file .. ".wav")
  reaper.GetSetProjectInfo(0, "RENDER_SETTINGS", 0, true); reaper.GetSetProjectInfo(0, "RENDER_BOUNDSFLAG", 1, true)
  reaper.GetSetProjectInfo(0, "RENDER_SRATE", 48000, true); reaper.GetSetProjectInfo(0, "RENDER_CHANNELS", 2, true)
  reaper.GetSetProjectInfo(0, "RENDER_TAILFLAG", 0, true)
  reaper.GetSetProjectInfo_String(0, "RENDER_FILE", DIR, true); reaper.GetSetProjectInfo_String(0, "RENDER_PATTERN", file, true)
  reaper.Main_OnCommand(42230, 0)
  logf:write(n, " ", how, " ", file, "\n"); logf:flush()
end
reaper.Main_SaveProjectEx(0, OUT .. "/_tmp_demo.rpp", 0); reaper.Main_openProject("noprompt:" .. OUT .. "/_tmp_demo.rpp")
reaper.Main_OnCommand(40860, 0)
logf:write("done\n"); logf:close()
