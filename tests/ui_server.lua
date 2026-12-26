-- Demo de la interfaz para tests/ui_test.py en un REAPER PROPIO (lo abre tests/ui_run.sh con -newinst; nunca el del
-- usuario). Pista con audio (fader en -inf), Nube Delay con un preset, ventana del FX flotante y play en loop.
-- Responde pedidos: si existe out/dump_req escribe out/dump.txt con los parámetros 1..26 y borra el pedido.
local ROOT = debug.getinfo(1, "S").source:match("^@(.*)/[^/]*$")
local OUT = ROOT .. "/out"
local function rd(f, d) local h = io.open(OUT .. "/" .. f); if not h then return d end local v = h:read("l"); h:close(); return v or d end
local FX = rd("fx.txt", "JS:Nube Delay/nube_delay.jsfx")
local PRESET = tonumber(rd("ui_preset.txt", "1"))
local AUDIO = os.getenv("HOME") .. "/Music/ClaudeBeats/Master/Nube baja (master X20).wav"
local n, tr = 0, nil
local function serve()
  local q = io.open(OUT .. "/dump_req")
  if q then
    q:close(); os.remove(OUT .. "/dump_req")
    local f = io.open(OUT .. "/dump.tmp", "w")
    for p = 0, 25 do
      local _, nm = reaper.TrackFX_GetParamName(tr, 0, p, ""); local _, v = reaper.TrackFX_GetFormattedParamValue(tr, 0, p, "")
      f:write(p + 1, " ", nm, " = ", v, "\n")
    end
    f:write("done\n"); f:close(); os.rename(OUT .. "/dump.tmp", OUT .. "/dump.txt")
  end
  reaper.defer(serve)
end
local function go()
  n = n + 1; if n < 60 then reaper.defer(go) return end
  reaper.Main_OnCommand(40859, 0)
  reaper.InsertTrackAtIndex(0, false); tr = reaper.GetTrack(0, 0)
  reaper.GetSetMediaTrackInfo_String(tr, "P_NAME", "Nube Delay demo", true); reaper.SetMediaTrackInfo_Value(tr, "D_VOL", 0)
  local item = reaper.AddMediaItemToTrack(tr); local take = reaper.AddTakeToMediaItem(item)
  reaper.SetMediaItemTake_Source(take, reaper.PCM_Source_CreateFromFile(AUDIO)); reaper.SetMediaItemInfo_Value(item, "D_LENGTH", 60)
  local fx = reaper.TrackFX_AddByName(tr, FX, false, -1)
  reaper.TrackFX_SetParam(tr, fx, 20, PRESET)
  reaper.TrackFX_Show(tr, fx, 3); reaper.GetSetRepeat(1); reaper.OnPlayButton()
  local f = io.open(OUT .. "/ui.txt", "w"); f:write("done\n"); f:close()
  serve()
end
reaper.defer(go)
