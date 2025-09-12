import pygame
from core.theme import BLACK, LOG_W, RIGHT_W, MARGIN
from core.ui import text, draw_header_center_logo, right_buttons, rect
def draw(surface, state, assets):
    surface.fill(BLACK); draw_header_center_logo(surface,"MENU",assets.logo_center)
    boxes=[]; y=28+14
    def opt(label,value):
        nonlocal y
        r=pygame.Rect(MARGIN+6,y,LOG_W-RIGHT_W-2*MARGIN-8,26); rect(surface,r)
        text(surface,label,r.x+8,r.y+4,16); text(surface,value,r.right-72,r.y+4,16)
        boxes.append((label,r)); y+=34
    opt("Temp Units","°C" if state.temp_c else "°F")
    opt("Speed Units","KMH" if state.speed_kmh else "MPH")
    opt("Auto Night","ON" if state.auto_night else "OFF")
    opt("Clock Style","ANALOG" if state.clock_mode=="analog" else "DIGITAL")
    opt("Brightness", f"{state.brightness:3d}%")
    btns=right_buttons(surface,["HOME","BACK","MENU"]); return btns,["HOME","BACK","MENU"],boxes
