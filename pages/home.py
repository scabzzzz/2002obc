import time, pygame
from core.theme import AMBER, BLACK, LOG_W, LOG_H, RIGHT_W, MARGIN, GUTTER
from core.ui import text, right_buttons, draw_analog_clock
from services.geo_weather import ambient_text_f

DEFAULT_TEMP_F = 75  # only used if no internet/GPS (fallback)

def draw(surface, state, assets):
    surface.fill(BLACK)

    # Small logo top-left
    if assets.logo_small:
        surface.blit(assets.logo_small, (MARGIN, MARGIN))
    # Title (optional small)
    text(surface, "BMW", (LOG_W - RIGHT_W - GUTTER)//2 - 14, MARGIN+4, size=18)

    # CONTENT AREA (left of buttons)
    content_w = LOG_W - RIGHT_W - GUTTER - 2*MARGIN
    content_x = MARGIN
    center_x  = content_x + content_w//2

    # Clock (analog by default per state)
    if state.clock_mode == "analog":
        cx = center_x
        cy = LOG_H//2 - 8
        r  = min(content_w, LOG_H//2)//2
        draw_analog_clock(surface, cx, cy, r)
        y_base = cy + r + 6
    else:
        t_str = time.strftime("%I:%M%p").lstrip("0")
        time_sz = 18
        time_surf = pygame.font.Font(assets.clock_font if assets.clock_font else None, time_sz).render(t_str, True, AMBER)
        surface.blit(time_surf, (content_x + 2, LOG_H//2 - 15))
        y_base = LOG_H//2 - 15 + time_sz + 6

    # Real ambient (if available), else fallback
    amb = ambient_text_f()
    if amb is None:
        amb = f"{DEFAULT_TEMP_F}°F"

    date_txt = time.strftime("%m-%d")  # no year
    line = f"{amb} | {date_txt}"

    f = pygame.font.Font(None, 24)
    w, h = f.size(line)
    line_x = center_x - w//2
    text(surface, line, line_x, y_base, size=24)

    # Oil change days (bottom-left as before)
    # (kept from previous behavior)
    try:
        od = (int(time.time()) - int(state.last_oil_ts)) // 86400
        text(surface, f"OIL {od} d", MARGIN+6, LOG_H-18, size=16)
    except Exception:
        pass

    # Right column buttons
    labels = ["VOLT","OIL","TEMP","MENU"]
    btns = right_buttons(surface, labels)
    return btns, labels
