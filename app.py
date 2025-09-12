#!/usr/bin/env python3
import os, sys, time, pygame
from core.theme import AMBER, BLACK, LOG_W, LOG_H
from core.state import State
from core.ui import fit_center_percent, night_dim_factor
import pages.home as page_home, pages.volt as page_volt, pages.oil as page_oil
import pages.temp as page_temp, pages.menu as page_menu, pages.brightness as page_brightness
PROJECT=os.path.dirname(os.path.abspath(__file__))
SPLASH=os.path.join(PROJECT,"splash.png")
CLOCK_FONT=os.path.join(PROJECT,"assets/fonts/PressStart2P-Regular.ttf")
class Assets:
    def __init__(self, splash_img):
        self.splash=splash_img
        self.logo_small  = pygame.transform.smoothscale(splash_img,(36,36)) if splash_img else None
        self.logo_center = pygame.transform.smoothscale(splash_img,(24,24)) if splash_img else None
        self.clock_font  = CLOCK_FONT if os.path.exists(CLOCK_FONT) else None
def load_img(path):
    try: return pygame.image.load(path).convert_alpha()
    except Exception: return None
def show_splash(screen, phys, img):
    if not img: return
    frame=fit_center_percent(img,phys,percent=0.70)
    lbl=pygame.font.Font(CLOCK_FONT if os.path.exists(CLOCK_FONT) else None,48).render("BMW",True,AMBER)
    frame.blit(lbl,((phys[0]-lbl.get_width())//2,phys[1]-lbl.get_height()-20))
    screen.blit(frame,(0,0)); pygame.display.flip(); pygame.time.wait(3000)
def main():
    fullscreen=("--fullscreen" in sys.argv) or ("-f" in sys.argv)
    pygame.init(); flags=pygame.FULLSCREEN if fullscreen else 0
    try:
        gps_start()
    except Exception:
        pass
    screen=pygame.display.set_mode((0,0), flags)
    pygame.display.set_caption("BMW 2002 OBC")
    info=pygame.display.Info(); phys=(info.current_w,info.current_h)
    logical=pygame.Surface((LOG_W,LOG_H)); clock=pygame.time.Clock()
    splash_img=load_img(SPLASH); show_splash(screen,phys,splash_img)
    assets=Assets(splash_img); state=State(PROJECT)
    last_btns=[]; last_labels=[]; menu_boxes=[]; oil_boxes=[]; bright_boxes=[]
    running=True
    while running:
        for e in pygame.event.get():
            if e.type==pygame.QUIT: running=False
            elif e.type==pygame.KEYDOWN and e.key in (pygame.K_ESCAPE,pygame.K_q): running=False
            elif e.type==pygame.MOUSEBUTTONDOWN:
                lx=int(e.pos[0]*(LOG_W/phys[0])); ly=int(e.pos[1]*(LOG_H/phys[1]))
                if state.page=="MENU" and menu_boxes:
                    for label,r in menu_boxes:
                        if r.collidepoint((lx,ly)):
                            if label=="Temp Units": state.temp_c=not state.temp_c
                            elif label=="Speed Units": state.speed_kmh=not state.speed_kmh
                            elif label=="Auto Night": state.auto_night=not state.auto_night
                            elif label=="Clock Style": state.clock_mode=("digital" if state.clock_mode=="analog" else "analog")
                            elif label=="Brightness": state.page="BRIGHTNESS"
                if state.page=="BRIGHTNESS" and bright_boxes:
                    for _,r in bright_boxes:
                        if r.collidepoint((lx,ly)):
                            rel=max(0,min(1,(lx-r.x)/max(1,r.w))); state.brightness=int(rel*100)
                if state.page=="OIL" and oil_boxes:
                    for label,r in oil_boxes:
                        if label=="RESET" and r.collidepoint((lx,ly)):
                            state.last_oil_ts=int(time.time()); state._save_oil_ts(state.last_oil_ts)
                for i,r in enumerate(last_btns):
                    if r.collidepoint((lx,ly)):
                        lab=last_labels[i]
                        if state.page=="HOME":
                            if lab in ("VOLT","OIL","TEMP","MENU"): state.page=lab
                        else:
                            if lab=="HOME": state.page="HOME"
                            elif lab=="BACK": state.page="MENU" if state.page=="BRIGHTNESS" else "HOME"
                            elif lab=="MENU": state.page="MENU"
        if state.page=="HOME":
            last_btns,last_labels=page_home.draw(logical,state,assets); menu_boxes=[]; oil_boxes=[]; bright_boxes=[]
        elif state.page=="VOLT":
            last_btns,last_labels,_=page_volt.draw(logical,state,assets); menu_boxes=[]; oil_boxes=[]; bright_boxes=[]
        elif state.page=="OIL":
            last_btns,last_labels,oil_boxes=page_oil.draw(logical,state,assets); menu_boxes=[]; bright_boxes=[]
        elif state.page=="TEMP":
            last_btns,last_labels=page_temp.draw(logical,state,assets); menu_boxes=[]; oil_boxes=[]; bright_boxes=[]
        elif state.page=="MENU":
            last_btns,last_labels,menu_boxes=page_menu.draw(logical,state,assets); oil_boxes=[]; bright_boxes=[]
        elif state.page=="BRIGHTNESS":
            last_btns,last_labels,bright_boxes=page_brightness.draw(logical,state,assets); menu_boxes=[]; oil_boxes=[]
        frame=pygame.transform.scale(logical, phys)
        dim=night_dim_factor(state.auto_night,state.brightness)
        if dim<1.0:
            dark=pygame.Surface(phys, pygame.SRCALPHA)
            dark.fill((0,0,0,int((1-dim)*255))); frame.blit(dark,(0,0))
        screen.blit(frame,(0,0)); pygame.display.flip(); clock.tick(30)
    pygame.quit()
if __name__=="__main__": main()
