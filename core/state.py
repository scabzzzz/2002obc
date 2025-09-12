import json, os, time
class State:
    def __init__(self, project_dir):
        self.project_dir = project_dir
        self.page = "HOME"
        self.temp_c = False
        self.speed_kmh = False
        self.brightness = 100
        self.auto_night = True
        self.clock_mode = "analog"   # or "analog"
        self._oil_file = os.path.join(project_dir, "oil.json")
        self.last_oil_ts = self._load_oil_ts()
    def _load_oil_ts(self):
        try:
            with open(self._oil_file,"r") as f: return int(json.load(f)["last_oil_ts"])
        except Exception:
            ts=int(time.time()); self._save_oil_ts(ts); return ts
    def _save_oil_ts(self, ts):
        try:
            with open(self._oil_file,"w") as f: json.dump({"last_oil_ts":int(ts)}, f)
        except Exception: pass
