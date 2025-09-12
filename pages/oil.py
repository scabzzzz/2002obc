import time, pygame
from core.theme import AMBER, BLACK, LOG_H, RIGHT_W, MARGIN, LOG_W
from core.ui import text, draw_header_center_logo, right_buttons, rect
FAKE_OILTMP="190 °F"
def draw(surface, state, assets):
    surface.fill(BLACK); draw_header_center_logo(surface,"OIL",assets.logo_center)
    y=28+12; text(surface,"TEMP",6+8,y,18); y+=20; text(surface,FAKE_OILTMP,6+20,y,28); y+=28
    od=(int(time.time())-int(state.last_oil_ts))//86400; text(surface,"CHANGE (days)",6+8,y,18); y+=20
    text(surface,f"{od} d",6+20,y,28)
    r=pygame.Rect(MARGIN+8, LOG_H-46, LOG_W-RIGHT_W-2*MARGIN-16, 28)
    rect(surface,r); text(surface,"RESET OIL TIMER", r.x+8, r.y+6, 18)
    btns=right_buttons(surface,["HOME","BACK","MENU"]); return btns,["HOME","BACK","MENU"],[("RESET",r)]
