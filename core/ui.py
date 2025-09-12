import time, math, pygame
from .theme import AMBER, BLACK, LOG_W, LOG_H, RIGHT_W, MARGIN, GUTTER, HEADER_H
def font(path_or_none, size): return pygame.font.Font(path_or_none, size)
def text(surf, s, x, y, size=18, color=AMBER, font_path=None):
    surf.blit(font(font_path, size).render(s, True, color), (x, y))
def rect(surf, r, w=1, color=AMBER): pygame.draw.rect(surf, color, r, width=w)
def right_buttons(surf, labels):
    btns=[]; rx=LOG_W-MARGIN-RIGHT_W; usable=LOG_H-HEADER_H-3*MARGIN
    h=max(28,(usable//len(labels))); y=HEADER_H+MARGIN
    for lab in labels:
        r=pygame.Rect(rx,y,RIGHT_W,h-GUTTER); rect(surf,r)
        s=pygame.font.Font(None,20).render(lab,True,AMBER)
        surf.blit(s,(r.x+(r.w-s.get_width())//2, r.y+(r.h-s.get_height())//2))
        btns.append(r); y+=h
    return btns
def night_dim_factor(auto_night: bool, brightness: int):
    if not auto_night: return brightness/100.0
    hhmm=int(time.strftime("%H%M")); base=0.6 if (hhmm>=2000 or hhmm<630) else 1.0
    return base*(brightness/100.0)
def fit_center_percent(img, phys, percent=0.70):
    iw,ih=img.get_size(); pw,ph=phys
    k=min(pw/iw,ph/ih)*percent; nw,nh=int(iw*k),int(ih*k)
    surf=pygame.Surface(phys, pygame.SRCALPHA); surf.fill(BLACK)
    surf.blit(pygame.transform.smoothscale(img,(nw,nh)),((pw-nw)//2,(ph-nh)//2)); return surf
def draw_header_center_logo(surf, title, logo_img):
    content_w=LOG_W-RIGHT_W-GUTTER-2*MARGIN; content_x=MARGIN
    if logo_img:
        lx=content_x+(content_w-logo_img.get_width())//2; surf.blit(logo_img,(lx,MARGIN))
    ts=pygame.font.Font(None,16).render(title,True,AMBER)
    tx=content_x+(content_w-ts.get_width())//2
    surf.blit(ts,(tx, MARGIN+(logo_img.get_height()+2 if logo_img else 4)))
    pygame.draw.line(surf,AMBER,(MARGIN,HEADER_H-2),(LOG_W-RIGHT_W-GUTTER,HEADER_H-2),1)
def draw_analog_clock(surf, cx, cy, r):
    for i in range(60):
        ang=math.radians(i*6-90); inner=r-6 if i%5 else r-10
        x1=cx+int(math.cos(ang)*inner); y1=cy+int(math.sin(ang)*inner)
        x2=cx+int(math.cos(ang)*r);     y2=cy+int(math.sin(ang)*r)
        pygame.draw.line(surf, AMBER, (x1,y1),(x2,y2), 1 if i%5 else 2)
    t=time.localtime(); sec=t.tm_sec; minute=t.tm_min+sec/60.0; hour=(t.tm_hour%12)+minute/60.0
    def hand(deg,len_,w):
        a=math.radians(deg-90); x=cx+int(math.cos(a)*len_); y=cy+int(math.sin(a)*len_)
        pygame.draw.line(surf, AMBER, (cx,cy),(x,y), w)
    hand(hour*30,  int(r*0.55),3); hand(minute*6,int(r*0.75),2); hand(sec*6,int(r*0.85),1)
