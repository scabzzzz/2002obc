from core.theme import BLACK
from core.ui import text, draw_header_center_logo, right_buttons
from services.geo_weather import ambient_text_f, location_text

FAKE_COOL = "182 °F"

def draw(surface, state, assets):
    surface.fill(BLACK)
    draw_header_center_logo(surface, "TEMPERATURE", assets.logo_center)

    y = 28 + 12
    # Coolant (placeholder)
    text(surface, "COOLANT", 6+8, y, 18); y += 20
    text(surface, FAKE_COOL, 6+20, y, 28); y += 28

    # Ambient (real)
    amb = ambient_text_f() or "--"
    text(surface, "AMBIENT", 6+8, y, 18); y += 20
    text(surface, amb, 6+20, y, 28); y += 22

    # Location (if we have it)
    loc = location_text()
    if loc:
        text(surface, loc, 6+20, y, 16); y += 20

    btns = right_buttons(surface, ["HOME","BACK","MENU"])
    return btns, ["HOME","BACK","MENU"]
