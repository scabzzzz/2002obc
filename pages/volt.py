from core.theme import BLACK
from core.ui import text, draw_header_center_logo, right_buttons
from services.pi_power import core_volts_v, cpu_temp_c, cpu_freq_mhz

def fmt(v, unit): return f"{v:.2f} {unit}" if isinstance(v,(int,float)) else "—"

def draw(surface, state, assets):
    surface.fill(BLACK)
    draw_header_center_logo(surface, "POWER", assets.logo_center)

    y = 28 + 12

    # Core voltage (CPU rail), CPU temp, CPU clock
    text(surface, "CPU VOLT", 6+8, y, 18); y += 22
    text(surface, fmt(core_volts_v(), "V"), 6+24, y, 30); y += 36

    text(surface, "CPU TEMP", 6+8, y, 18); y += 22
    t = cpu_temp_c()
    text(surface, f"{t:.1f} °C" if t is not None else "—", 6+24, y, 30); y += 36

    text(surface, "CPU CLOCK", 6+8, y, 18); y += 22
    f = cpu_freq_mhz()
    text(surface, f"{f:.0f} MHz" if f is not None else "—", 6+24, y, 30); y += 8

    btns = right_buttons(surface, ["HOME","BACK","MENU"])
    return btns, ["HOME","BACK","MENU"], []
