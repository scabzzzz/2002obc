import os, subprocess

VCGENCMD = "/usr/bin/vcgencmd"

def _have_vcgencmd() -> bool:
    return os.path.exists(VCGENCMD) and os.access(VCGENCMD, os.X_OK)

def _run(args):
    if not _have_vcgencmd():
        return None
    try:
        return subprocess.check_output([VCGENCMD] + args, text=True).strip()
    except Exception:
        return None

def cpu_temp_c():
    s = _run(["measure_temp"])
    if s and s.startswith("temp=") and s.endswith("'C"):
        try: return float(s[5:-2])
        except Exception: pass
    try:
        with open("/sys/class/thermal/thermal_zone0/temp") as f:
            return int(f.read().strip())/1000.0
    except Exception:
        return None

def core_volts_v():
    # Try explicit 'core', then generic
    for args in (["measure_volts","core"], ["measure_volts"]):
        s = _run(args)
        if s and s.startswith("volt=") and s.endswith("V"):
            try: return float(s[5:-1])
            except Exception: pass
    return None

def cpu_freq_mhz():
    s = _run(["measure_clock","arm"])  # frequency(48)=1500000000
    if s and "=" in s:
        try:
            hz = int(s.split("=")[1])
            return hz/1_000_000.0
        except Exception:
            pass
    return None
