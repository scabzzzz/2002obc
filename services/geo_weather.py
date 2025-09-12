import time, requests, threading
from typing import Optional, Tuple
from .gps_reader import get_fix

_UA = {"User-Agent":"2002OBC/1.0 (Pi GPS weather)"}
_rev_cache = {"t":0.0, "lat":None, "lon":None, "city":None, "state":None}
_wx_cache  = {"t":0.0, "lat":None, "lon":None, "temp_c":None}
_lock = threading.Lock()

def _close(a,b,eps=0.01):
    return (a is not None and b is not None and abs(a-b)<eps)

def reverse_geocode(lat:float, lon:float, max_age=3600) -> Tuple[Optional[str],Optional[str]]:
    now=time.time()
    with _lock:
        if (now-_rev_cache["t"]<max_age and _close(lat,_rev_cache["lat"]) and _close(lon,_rev_cache["lon"])):
            return _rev_cache["city"], _rev_cache["state"]
    url=f"https://nominatim.openstreetmap.org/reverse?format=jsonv2&lat={lat:.6f}&lon={lon:.6f}"
    try:
        j=requests.get(url,headers=_UA,timeout=4).json()
        addr=j.get("address",{})
        city = addr.get("city") or addr.get("town") or addr.get("village") or addr.get("hamlet")
        state= addr.get("state")
        with _lock:
            _rev_cache.update({"t":now,"lat":lat,"lon":lon,"city":city,"state":state})
        return city,state
    except Exception:
        return None,None

def fetch_temp_c(lat:float, lon:float, max_age=300) -> Optional[float]:
    now=time.time()
    with _lock:
        if (now-_wx_cache["t"]<max_age and _close(lat,_wx_cache["lat"]) and _close(lon,_wx_cache["lon"])):
            return _wx_cache["temp_c"]
    url=f"https://api.open-meteo.com/v1/forecast?latitude={lat:.5f}&longitude={lon:.5f}&current=temperature_2m"
    try:
        j=requests.get(url,timeout=4).json()
        tc=j.get("current",{}).get("temperature_2m")
        with _lock:
            _wx_cache.update({"t":now,"lat":lat,"lon":lon,"temp_c":tc})
        return tc
    except Exception:
        return None

def ambient_text_f() -> Optional[str]:
    lat,lon,_=get_fix()
    if lat is None or lon is None: return None
    tc=fetch_temp_c(lat,lon)
    if tc is None: return None
    return f"{tc*9/5+32:.0f}°F"

def location_text() -> Optional[str]:
    lat,lon,_=get_fix()
    if lat is None or lon is None: return None
    city,state=reverse_geocode(lat,lon)
    if city and state: return f"{city}, {state}"
    if city: return city
    if state: return state
    return None
