import threading, time
from typing import Optional
try:
    from gps import gps, WATCH_ENABLE, WATCH_NEWSTYLE
except Exception:
    gps = None

class GPSState:
    def __init__(self):
        self.lock = threading.Lock()
        self.ts = 0.0
        self.lat: Optional[float] = None
        self.lon: Optional[float] = None
        self.fix_ok = False

_state = GPSState()
_thread = None
_running = False

def _loop():
    global _running
    _running = True
    if gps is None:
        return
    session = gps(mode=WATCH_ENABLE | WATCH_NEWSTYLE)
    while _running:
        try:
            rep = session.next()
            if rep.get('class') == 'TPV':
                with _state.lock:
                    _state.ts = time.time()
                    _state.lat = getattr(rep, 'lat', None)
                    _state.lon = getattr(rep, 'lon', None)
                    _state.fix_ok = (getattr(rep, 'mode', 1) >= 2) and (_state.lat is not None) and (_state.lon is not None)
        except StopIteration:
            time.sleep(0.5)
        except Exception:
            time.sleep(0.5)

def start():
    global _thread
    if _thread: return
    t = threading.Thread(target=_loop, daemon=True)
    t.start()
    _thread = t

def get_fix(max_age=30):
    with _state.lock:
        fresh = (time.time() - _state.ts) <= max_age
        if _state.fix_ok and fresh:
            return (_state.lat, _state.lon, _state.ts)
        return (None, None, None)
