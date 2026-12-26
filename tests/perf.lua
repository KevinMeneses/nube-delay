-- CPU en el peor caso: 10 instancias con todo encendido, render de 60 s del premaster de Nube baja.
local OUT = debug.getinfo(1, "S").source:match("^@(.*)/[^/]*$") .. "/out"
local AUDIO = os.getenv("HOME") .. "/Music/ClaudeBeats/Mezcla/nube_baja_mezcla_premaster_X20.wav"
os.execute('mkdir -p "' .. OUT .. '"')
local f = io.open(OUT .. "/perf.txt", "w")
local h = io.open(OUT .. "/fx.txt"); local FX = h and h:read("l") or "JS:Nube Delay/nube_delay.jsfx"; if h then h:close() end
reaper.Main_OnCommand(40859, 0)
reaper.InsertTrackAtIndex(0, false); local tr = reaper.GetTrack(0, 0)
local item = reaper.AddMediaItemToTrack(tr); local take = reaper.AddTakeToMediaItem(item)
reaper.SetMediaItemTake_Source(take, reaper.PCM_Source_CreateFromFile(AUDIO))
reaper.SetMediaItemInfo_Value(item, "D_LENGTH", 60)
local function render(name, nfx)
  while reaper.TrackFX_GetCount(tr) > 0 do reaper.TrackFX_Delete(tr, 0) end
  for k = 1, nfx do
    local fx = reaper.TrackFX_AddByName(tr, FX, false, -1)
    for p, v in pairs({[5] = 1, [6] = 1, [9] = 50, [10] = 50, [12] = 100, [14] = 12}) do reaper.TrackFX_SetParam(tr, fx, p, v) end
    if os.getenv("NUBE_TODO12") ~= "0" then for p, v in pairs({[21] = 1, [22] = 1, [23] = 100, [24] = 50}) do reaper.TrackFX_SetParam(tr, fx, p, v) end end
  end
  os.remove(OUT .. "/" .. name .. ".wav")
  reaper.GetSetProjectInfo(0, "RENDER_SETTINGS", 0, true); reaper.GetSetProjectInfo(0, "RENDER_BOUNDSFLAG", 1, true)
  reaper.GetSetProjectInfo_String(0, "RENDER_FILE", OUT, true); reaper.GetSetProjectInfo_String(0, "RENDER_PATTERN", name, true)
  local t0 = reaper.time_precise(); reaper.Main_OnCommand(42230, 0); return reaper.time_precise() - t0
end
local t_empty = render("perf_vacio", 0)
local t_full = render("perf_todo", 10)
f:write(string.format("sin plugin %.2f s | 10 instancias en el peor caso %.2f s (60 s de audio) -> %.2f %% de un nucleo por instancia\n",
  t_empty, t_full, (t_full - t_empty) / 60 / 10 * 100))
reaper.Main_SaveProjectEx(0, OUT .. "/_tmp_perf.rpp", 0); reaper.Main_openProject("noprompt:" .. OUT .. "/_tmp_perf.rpp"); reaper.Main_OnCommand(40860, 0)
f:write("done\n"); f:close()
