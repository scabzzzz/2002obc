import pygame
from core.theme import BLACK, LOG_W, RIGHT_W, MARGIN
from core.ui import text, draw_header_center_logo, right_buttons, rect
def draw(surface, state, assets):
    surface.fill(BLACK); draw_header_center_logo(surface,"BRIGHTNESS",assets.logo_center)
    bar=pygame.Rect(MARGIN+10, 28+40, LOG_W-RIGHT_W-2*MARGIN-20, 18)
    rect(surface,bar,1); fillw=int((state.brightness/100)*(bar.w-2))
    pygame.draw.rect(surface,(224,122,0),(bar.x+1,bar.y+1,fillw,bar.h-2))
    text(surface,f"{state.brightness:3d}%",bar.x,bar.y-26,22)
    btns=right_buttons(surface,["HOME","BACK","MENU"]); return btns,["HOME","BACK","MENU"],[("BAR",bar)]
