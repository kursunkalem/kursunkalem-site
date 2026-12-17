"""Room scenes for 'Kurşun Kalem – Bir okulun hikâyesi', set in the user's real room.
Renders three segments that replace the original's room scenes, same timing:
  A: 0.0–19.0 s   B: 34.0–40.0 s   C: 74.1–78.0 s
"""
import sys, math, subprocess
import numpy as np, cv2, cairocffi as cairo
import anim
from anim import (W, H, FPS, hexc, clamp, ease, eout, lerp, prog, rect, poly, circle, glow, NAVY, YEL)

CAPF = "DM Sans"
REF = "/home/claude/ref"

# ------------------------------------------------------------ helpers
def surf_ctx():
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); return s, cairo.Context(s)

def to_np(s):
    s.flush(); return np.ndarray((H, W, 4), np.uint8, s.get_data()).copy()

def from_np(a):
    a = np.ascontiguousarray(a)
    return cairo.ImageSurface.create_for_data(bytearray(a.tobytes()), cairo.FORMAT_RGB24, W, H)

def blur_np(a, k=41):
    small = cv2.resize(a, (W//4, H//4), interpolation=cv2.INTER_AREA)
    small = cv2.GaussianBlur(small, (0, 0), k/4)
    return cv2.resize(small, (W, H), interpolation=cv2.INTER_LINEAR)

def load_ref(n):
    im = cv2.imread(f"{REF}/b_{n}.png")  # BGR
    return np.dstack([im, np.full(im.shape[:2], 255, np.uint8)])

def caption(c, t, caps):
    for a, b, s in caps:
        if a <= t <= b:
            al = min(prog(t, a, a+0.3), 1-prog(t, b-0.3, b))
            c.select_font_face(CAPF, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(27)
            tw = c.text_extents(s)[4]
            rect(c, W/2-tw/2-22, 600, tw+44, 54, (0.09, 0.09, 0.15, 0.88*al), r=10)
            c.set_source_rgba(1, 1, 1, al); c.move_to(W/2-tw/2, 636); c.show_text(s)

def label(c, s, x, y, size, col, spacing=0.0, bold=True, align='center'):
    c.select_font_face(CAPF, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)
    tw = sum(c.text_extents(ch)[4] + spacing for ch in s) - spacing
    cx = x - tw/2 if align == 'center' else x
    c.set_source_rgba(*col)
    for ch in s:
        c.move_to(cx, y); c.show_text(ch); cx += c.text_extents(ch)[4] + spacing

# ------------------------------------------------------------ mascot (matches the site's pencil: tip up, eraser down)
def mascot(c, x, y, ang, L, look=0.0, blink=0.0, arms='down', wave=0.0, tilt_face=0.0, glowa=0.0, mood='smile'):
    Wd = L*0.2
    c.save(); c.translate(x, y); c.rotate(ang)
    if glowa > 0: glow(c, 0, -L*0.5, L*0.9, '#FDE68A', 0.5*glowa)
    # shadow
    if abs(ang) < 0.3:
        c.save(); c.scale(1, 0.18); circle(c, 0, 0, Wd*1.4, (0, 0, 0, 0.25)); c.restore()
    lw = max(1.5, L*0.018)
    # arms
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(lw*1.2); c.set_source_rgba(*hexc(NAVY))
    ay = -L*0.36
    if arms == 'down':
        pts = [(-1, (-Wd*1.15, -L*0.25)), (1, (Wd*1.15, -L*0.25))]
    elif arms == 'up':
        pts = [(-1, (-Wd*1.2, -L*0.55)), (1, (Wd*1.2, -L*0.55))]
    else:  # wave with right arm
        a = -1.2 + 0.45*math.sin(wave*math.pi*8)
        pts = [(-1, (-Wd*1.15, -L*0.25)), (1, (Wd/2 + L*0.2*math.cos(a), ay + L*0.2*math.sin(a)))]
    for col, wmul in ((hexc('#E5E7EB', 0.85), 2.6), (hexc(NAVY), 1.2)):
        c.set_source_rgba(*col); c.set_line_width(lw*wmul)
        for sgn, (hx, hy) in pts:
            sx = sgn*Wd/2
            c.move_to(sx, ay); c.curve_to(sx + sgn*Wd*0.5, ay, hx, (ay+hy)/2 - L*0.02, hx, hy); c.stroke()
    for sgn, (hx, hy) in pts:
        circle(c, hx, hy, lw*1.9, NAVY); circle(c, hx, hy, lw*1.3, '#FFFFFF')
    # eraser + band
    rect(c, -Wd/2, -L*0.1, Wd, L*0.1, '#F472B6', r=Wd*0.18)
    rect(c, -Wd/2, -L*0.1, Wd, L*0.04, '#F9A8D4')
    rect(c, -Wd/2-1, -L*0.17, Wd+2, L*0.075, '#D1D5DB')
    c.set_source_rgba(0.6, 0.62, 0.66, 1); c.set_line_width(lw*0.6)
    for k in range(3):
        yy = -L*0.155 + k*L*0.022; c.move_to(-Wd/2, yy); c.line_to(Wd/2, yy); c.stroke()
    # body
    rect(c, -Wd/2, -L*0.80, Wd, L*0.635, '#FBBF24')
    rect(c, -Wd/2, -L*0.80, Wd*0.3, L*0.635, '#F59E0B')
    rect(c, Wd*0.2, -L*0.80, Wd*0.12, L*0.635, '#FCD34D')
    # cone + graphite
    poly(c, [(-Wd/2, -L*0.80), (Wd/2, -L*0.80), (0, -L*1.0)], '#F5D0A9')
    poly(c, [(-Wd*0.14, -L*0.945), (Wd*0.14, -L*0.945), (0, -L*1.0)], '#1F2937')
    c.set_source_rgba(0.85, 0.65, 0.4, 1); c.set_line_width(lw*0.6)
    for dx in (-Wd*0.3, -Wd*0.05, Wd*0.2):
        c.move_to(dx, -L*0.80); c.line_to(dx + Wd*0.06, -L*0.83); c.line_to(dx+Wd*0.12, -L*0.80); c.stroke()
    # face
    fy = -L*0.52
    c.save(); c.translate(Wd*0.04*tilt_face, 0)
    for dx in (-Wd*0.2, Wd*0.2):
        circle(c, dx, fy, Wd*0.13, '#FFFFFF')
        c.save(); c.translate(dx + Wd*0.05*look, fy); c.scale(1, max(0.1, 1-blink))
        circle(c, 0, 0, Wd*0.075, '#3F2A1E'); c.restore()
        c.set_source_rgba(*hexc('#7C4A1E')); c.set_line_width(lw*0.7)
        bro = -Wd*0.02 if mood == 'sad' else 0
        c.move_to(dx - Wd*0.12, fy - Wd*0.22 + (bro if dx > 0 else -bro)); c.line_to(dx + Wd*0.12, fy - Wd*0.22 - (bro if dx > 0 else -bro)); c.stroke()
    c.set_source_rgba(*hexc('#7C2D12')); c.set_line_width(lw*0.8)
    if mood == 'sad':
        c.arc(0, fy + Wd*0.42, Wd*0.12, 1.2*math.pi, 1.8*math.pi); c.stroke()
    elif mood == 'wow':
        circle(c, 0, fy + Wd*0.32, Wd*0.08, '#7C2D12')
    else:
        c.arc(0, fy + Wd*0.18, Wd*0.14, 0.2*math.pi, 0.8*math.pi); c.stroke()
    c.restore()
    c.restore()


def hand(c, x, y, ang, sz, t=0.0, typing=False, spread=0.0, skin='#D9A07A'):
    """back of a hand with four fingers and a thumb; ang = direction the fingers point"""
    c.save(); c.translate(x, y); c.rotate(ang + math.pi/2)  # fingers point to local -y
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    fw = sz*0.42
    for k in range(4):
        off = (k-1.5)*sz*0.36*(1+spread*0.6)
        fa = (k-1.5)*0.12*(1+spread*2.5)
        ln = sz*(0.95 if k in (1, 2) else 0.8)
        if typing: ln *= 1 - 0.18*max(0, math.sin(t*14 + k*1.7))
        x0, y0 = off, -sz*0.4
        x1, y1 = x0 + ln*math.sin(fa), y0 - ln*math.cos(fa)
        c.set_source_rgba(*hexc('#A86E4C')); c.set_line_width(fw+1.6); c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()
        c.set_source_rgba(*hexc(skin)); c.set_line_width(fw); c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()
    # thumb
    ta = -1.1 - spread*0.5
    c.set_source_rgba(*hexc('#A86E4C')); c.set_line_width(fw+1.6)
    c.move_to(-sz*0.45, sz*0.05); c.line_to(-sz*0.45 + sz*0.7*math.cos(ta+math.pi), sz*0.05 + sz*0.7*math.sin(ta)); c.stroke()
    c.set_source_rgba(*hexc(skin)); c.set_line_width(fw)
    c.move_to(-sz*0.45, sz*0.05); c.line_to(-sz*0.45 + sz*0.7*math.cos(ta+math.pi), sz*0.05 + sz*0.7*math.sin(ta)); c.stroke()
    # palm
    c.save(); c.scale(1, 1.1); circle(c, 0, 0, sz*0.62, '#A86E4C'); circle(c, 0, 0, sz*0.55, skin); c.restore()
    c.restore()

def hand_flat(c, x, y, sz, ang=0.0, t=0.0, typing=False, thumb_side=-1, spread=0.0, skin='#D9A07A'):
    """back of a hand resting flat, seen from behind: four short fingers pointing away (local up)"""
    OUT = '#B07A57'
    c.save(); c.translate(x, y); c.rotate(ang)
    fw, fl = sz*0.24, sz*0.5
    for k in range(4):
        fx = (k-1.5)*fw*1.05*(1+spread*0.5)
        bob = sz*0.08*max(0, math.sin(t*16 + k*1.9)) if typing else 0
        ln = fl*(1.0 if k in (1, 2) else 0.82)
        c.save(); c.translate(fx, -sz*0.28 + bob); c.rotate((k-1.5)*0.08*(1+spread*3))
        rect(c, -fw/2-0.6, -ln-0.6, fw+1.2, ln+1.2+fw/2, OUT, r=fw/2+0.6)
        rect(c, -fw/2, -ln, fw, ln+fw/2, skin, r=fw/2)
        c.restore()
    # thumb on the inner side
    c.save(); c.translate(thumb_side*sz*0.55, -sz*0.02); c.rotate(thumb_side*0.9)
    rect(c, -fw/2-0.6, -fl*0.75-0.6, fw+1.2, fl*0.75+1.2, OUT, r=fw/2+0.6); rect(c, -fw/2, -fl*0.75, fw, fl*0.75, skin, r=fw/2)
    c.restore()
    # back of the hand
    rect(c, -sz*0.6-0.6, -sz*0.36-0.6, sz*1.2+1.2, sz*0.62+1.2, OUT, r=sz*0.28)
    rect(c, -sz*0.6, -sz*0.36, sz*1.2, sz*0.62, skin, r=sz*0.26)
    c.set_source_rgba(1, 1, 1, 0.18); c.set_line_width(1); c.move_to(-sz*0.35, -sz*0.2); c.line_to(sz*0.3, -sz*0.2); c.stroke()
    c.restore()

# ------------------------------------------------------------ teacher seen from behind, sitting at the desk
def teacher_back(c, t, write=True, stretch=0.0):
    bob = 1.5*math.sin(t*1.1)
    hx, hy = 905, 316 + bob
    # arms on the desk (sleeves visible beside the chair back)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    w = 3*math.sin(t*9) if write else 0
    for sgn in (-1, 1):
        sx = 905 + sgn*52
        if stretch > 0:
            ex, ey = lerp(905 + sgn*62, 905 + sgn*95, stretch), lerp(380, 255, stretch)
        else:
            ex, ey = 905 + sgn*(98 if sgn > 0 else 96), 380
        c.set_source_rgba(*hexc('#F3F4F6')); c.set_line_width(22)
        c.move_to(sx, 360 + bob); c.line_to(ex, ey); c.stroke()
        c.set_source_rgba(*hexc('#E5E7EB')); c.set_line_width(3); c.move_to(ex-8, ey-3); c.line_to(ex+8, ey+3); c.stroke()  # cuff
        if stretch > 0.05:
            hand_flat(c, ex + sgn*3, ey - 8, 13, ang=sgn*lerp(0.2, 0.45, stretch), thumb_side=-sgn, spread=stretch)
        else:
            hand_flat(c, ex + sgn*2, ey - 1, 12, ang=sgn*0.12, t=t, typing=(write and sgn < 0), thumb_side=-sgn)
    # torso + head
    poly(c, [(848, 420), (858, 350+bob), (952, 350+bob), (962, 420)], '#F3F4F6')
    SKIN, SKIN_D, HAIR, HAIR_L = '#D9A07A', '#C2875F', '#1C1410', '#3B2A1F'
    # neck + shirt collar
    rect(c, hx-10, hy+14, 20, 26, SKIN)
    rect(c, hx-10, hy+14, 20, 6, SKIN_D)
    rect(c, hx-15, hy+26, 30, 9, '#FFFFFF', r=3)
    c.set_source_rgba(0.75, 0.77, 0.8, 1); c.set_line_width(1)
    c.move_to(hx-14, hy+30); c.curve_to(hx-5, hy+32, hx+5, hy+32, hx+14, hy+30); c.stroke()
    # head (slightly oval)
    c.save(); c.translate(hx, hy); c.scale(23/27, 1); circle(c, 0, 0, 27, SKIN); c.restore()
    # hair: covers crown and back, ends above the ears, neat tapered nape
    c.new_path()
    c.move_to(hx-23, hy-2)
    c.curve_to(hx-25, hy-22, hx-14, hy-31, hx, hy-31)
    c.curve_to(hx+14, hy-31, hx+25, hy-22, hx+23, hy-2)
    c.curve_to(hx+22, hy+5, hx+19, hy+11, hx+15, hy+14)
    c.curve_to(hx+8, hy+17, hx-8, hy+17, hx-15, hy+14)
    c.curve_to(hx-19, hy+11, hx-22, hy+5, hx-23, hy-2)
    c.close_path(); c.set_source_rgba(*hexc(HAIR)); c.fill()
    # soft fade at the nape
    g = cairo.LinearGradient(0, hy+9, 0, hy+17)
    g.add_color_stop_rgba(0, 0.11, 0.08, 0.06, 0); g.add_color_stop_rgba(1, 0.85, 0.63, 0.48, 0.55)
    c.save(); c.rectangle(hx-16, hy+9, 32, 9); c.clip()
    c.move_to(hx-15, hy+14); c.curve_to(hx-8, hy+17, hx+8, hy+17, hx+15, hy+14); c.line_to(hx+15, hy+9); c.line_to(hx-15, hy+9); c.close_path()
    c.set_source(g); c.fill(); c.restore()
    # hair texture, kept inside the hair: a crown swirl and a few combed lines
    c.save(); c.translate(hx, hy); c.scale(23/27, 1); c.arc(0, 0, 26.5, math.pi, 2*math.pi); c.restore()
    c.save(); c.clip()
    c.set_source_rgba(*hexc(HAIR_L, 0.8)); c.set_line_width(1.0); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(5):
        dx = -12 + k*6
        c.move_to(hx+2, hy-20); c.curve_to(hx+dx*0.6, hy-14, hx+dx, hy-8, hx+dx*1.2, hy-1); c.stroke()
    c.restore()
    c.set_source_rgba(1, 1, 1, 0.06); c.set_line_width(2.5); c.arc(hx-3, hy-12, 14, math.pi*1.15, math.pi*1.5); c.stroke()
    # ears on top of the hair edge
    for sgn in (-1, 1):
        c.save(); c.translate(hx + sgn*23, hy+3); c.scale(0.6, 1); circle(c, 0, 0, 8, SKIN); c.restore()
        c.save(); c.translate(hx + sgn*23.5, hy+3); c.scale(0.35, 0.7); circle(c, 0, 0, 8, SKIN_D); c.restore()


def coffee_mug(c, x, y, sc, t, steam=True):
    """x,y = bottom centre of the mug"""
    c.save(); c.translate(x, y); c.scale(sc, sc)
    c.save(); c.scale(1, 0.25); circle(c, 0, 0, 16, (0, 0, 0, 0.2)); c.restore()
    c.set_source_rgba(*hexc('#B91C1C')); c.set_line_width(4)
    c.arc(13, -13, 7, -math.pi/2, math.pi/2); c.stroke()
    rect(c, -13, -28, 26, 28, '#DC2626', r=4)
    rect(c, -9, -24, 4, 18, (1, 1, 1, 0.35), r=2)
    c.save(); c.translate(0, -28); c.scale(1, 0.3); circle(c, 0, 0, 13, '#B91C1C'); circle(c, 0, 0, 10.5, '#4A2511'); c.restore()
    if steam:
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(2.4)
        for k in range(3):
            ph = (t*0.6 + k*0.33) % 1
            c.set_source_rgba(1, 1, 1, 0.75*(1-ph))
            xx = -6 + k*6; yy = -32 - ph*14
            c.move_to(xx, yy); c.curve_to(xx-4, yy-6, xx+4, yy-10, xx, yy-16); c.stroke()
    c.restore()

def desk_props(c, t, night=True, monitor=True, papers=True):
    if papers:
        for k in range(9):  # left stack
            rect(c, 752 + (k % 2)*2, 386 - k*5, 46, 5, '#FFFFFF' if k % 2 else '#F3F4F6')

    rect(c, 790, 382, 150, 8, '#374151', r=2); rect(c, 794, 383, 142, 4, '#4B5563', r=1)
    c.save(); c.translate(1004, 386); c.scale(1, 0.55); circle(c, 0, 0, 8, '#374151'); c.restore()
    coffee_mug(c, 1062, 390, 0.85, t, steam=night)
    if monitor:  # screen lit with a document
        rect(c, 810, 305, 180, 76, '#1E3A8A', r=2)
        rect(c, 822, 314, 156, 58, '#E0E7FF')
        c.set_source_rgba(0.4, 0.45, 0.6, 0.8); c.set_line_width(2)
        for k in range(5):
            c.move_to(830, 324 + k*10); c.line_to(830 + 60 + (k*37 % 70), 324 + k*10); c.stroke()

# ------------------------------------------------------------ segment A (0–19 s)
CAPS_A = [(0.75, 2.65, "Saat gece yarısına yaklaşıyordu."),
          (3.0, 5.2, "Kürşat Bey hâlâ masasındaydı."),
          (5.5, 9.85, "Ekranına öğrencilerinin soruları düşüyordu."),
          (10.9, 13.4, "Soruların ardı arkası kesilmiyordu…"),
          (13.7, 18.4, "Ama bir soru, Kürşat Bey'in aklından hiç çıkmadı.")]

QUESTIONS = ["Hocam, −2² neden −4?", "Üslü ifadelerde takıldım", "Paragrafta hep yanlış yapıyorum",
             "Yarın sınav var, yardım!", "Kareköklü ifadeler çok zor"]
NAMES = ["Ahmet", "Burak", "Elif", "Sinan", "Ayşe", "Can"]
AVC = ['#F97316', '#8B5CF6', '#10B981', '#EC4899', '#0EA5E9', '#EAB308']

def bubble(c, x, y, txt, size, alpha, av=None, hl=False, maxw=None):
    c.select_font_face(CAPF, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    tw = c.text_extents(txt)[4]
    pad = size*0.6; avr = size*0.75 if av is not None else 0
    nmw = (c.text_extents(NAMES[av % len(NAMES)] + ": ")[4] + size*0.25) if av is not None else 0
    w = tw + pad*2 + nmw; h = size*2.0
    bg = hexc('#FDE047', alpha) if hl else hexc('#FFFFFF', alpha)
    rect(c, x+1, y+2, w, h, (0, 0, 0, 0.18*alpha), r=h/2)
    rect(c, x, y, w, h, bg, r=h/2)
    tx = x + pad
    if av is not None:
        nm = NAMES[av % len(NAMES)] + ":"
        c.set_source_rgba(*hexc(AVC[av % len(AVC)], alpha)); c.move_to(tx, y + h/2 + size*0.35); c.show_text(nm)
        tx += c.text_extents(nm + " ")[4] + size*0.25
    c.set_source_rgba(*hexc(NAVY, alpha)); c.move_to(tx, y + h/2 + size*0.35); c.show_text(txt)
    return w, h

def phone_on_desk(c, t, buzz):
    dx = 1.5*math.sin(t*60)*buzz
    c.save(); c.translate(968 + dx, 388); rect(c, -14, -4, 28, 5, '#111827', r=2)
    if buzz > 0:
        c.set_operator(cairo.OPERATOR_ADD); glow(c, 0, -3, 26, '#93C5FD', 0.5*buzz); c.set_operator(cairo.OPERATOR_OVER)
    c.restore()

def wide_night(t, s, cx, cy, mode='night', teacher=True, write=True, stretch=0.0, mon=True, papers=True, clock_t=None, extra=None):
    sf, c = surf_ctx()
    cx = clamp(cx, 640/s, 1280-640/s); cy = clamp(cy, 360/s, 720-360/s)
    c.translate(W/2, H/2); c.scale(s, s); c.translate(-cx, -cy)
    def hook(cc):
        if teacher: teacher_back(cc, t, write=write, stretch=stretch)
        if extra: extra(cc)
    ck = None
    if clock_t is not None:
        h, m = clock_t
        ck = ((h % 12 + m/60)/12*2*math.pi, m/60*2*math.pi)
    # desk items drawn before chair & teacher: draw via hook order: props first
    def hook2(cc):
        desk_props(cc, t, monitor=mon, papers=papers)
        hook(cc)
    anim.room(c, t, desk_note=False, pencil_on_desk=False, hook=hook2, mode=mode, clock=ck)
    if mode == 'night' and mon:
        c.set_operator(cairo.OPERATOR_ADD); glow(c, 900, 340, 140, '#93C5FD', 0.25); c.set_operator(cairo.OPERATOR_OVER)
    return sf

def tiny_pencil(c, x, y):
    """the pencil, small, lying on the desk in the wide shot"""
    c.save(); c.translate(x, y); rect(c, 0, -3, 22, 4, YEL); poly(c, [(22, -3), (22, 1), (27, -1)], '#F5D0A9'); rect(c, -4, -3, 4, 4, '#F472B6'); c.restore()

_bgA = None
def closeup_bg_A():
    """blurred background for the desk-level close-up: Elif (front), aquarium & lamp bokeh from the room"""
    global _bgA
    if _bgA is not None: return _bgA
    sf, c = surf_ctx()
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.09, 0.1, 0.22); g.add_color_stop_rgb(1, 0.12, 0.12, 0.25)
    c.set_source(g); c.paint()
    c.set_operator(cairo.OPERATOR_ADD)
    glow(c, 330, 250, 330, '#34D399', 0.35)   # big aquarium
    glow(c, 120, 300, 200, '#8B5CF6', 0.3)    # window glow
    glow(c, 1130, 260, 160, '#A78BFA', 0.35)  # small lamp
    c.set_operator(cairo.OPERATOR_OVER)
    for (bx, by, br, col) in [(200, 120, 30, '#5EEAD4'), (1030, 90, 26, '#C4B5FD'), (1180, 330, 34, '#60A5FA'), (90, 420, 22, '#5EEAD4'), (560, 70, 24, '#FDE68A')]:
        circle(c, bx, by, br, hexc(col, 0.45))
    # Elif, facing the camera, out of focus
    rect(c, 700, 300, 260, 300, '#E5E7EB', r=110)
    poly(c, [(818, 305), (842, 305), (850, 450), (830, 475), (810, 450)], '#7F1D1D')
    circle(c, 830, 230, 60, '#D9A07A')
    c.new_path(); c.arc(830, 222, 64, math.pi*0.98, math.pi*2.02)
    c.line_to(892, 232); c.line_to(882, 208)
    c.curve_to(860, 190, 815, 196, 786, 206)
    c.line_to(772, 232); c.close_path(); c.set_source_rgba(*hexc('#1C1410')); c.fill()
    c.set_source_rgba(*hexc('#F3F4F6')); c.set_line_width(16); c.move_to(950, 560); c.line_to(950, 420); c.stroke()
    c.set_source_rgba(*hexc(YEL)); c.set_line_width(14); c.move_to(900, 420); c.line_to(950, 340); c.stroke()
    a = blur_np(to_np(sf), 60)
    _bgA = a
    return a

def desk_closeup(c, night=True):
    g = cairo.LinearGradient(0, 470, 0, H)
    if night:
        g.add_color_stop_rgb(0, 0.82, 0.84, 0.9); g.add_color_stop_rgb(1, 0.55, 0.57, 0.68)
    else:
        g.add_color_stop_rgb(0, 0.95, 0.95, 0.97); g.add_color_stop_rgb(1, 0.8, 0.8, 0.85)
    c.set_source(g); c.rectangle(0, 470, W, H-470); c.fill()
    rect(c, 0, 468, W, 4, (1, 1, 1, 0.6))

def paper_stack(c, x, y):
    for k in range(4):
        rect(c, x + (k % 2)*6, y - 14 - k*12, 300, 14, '#FFFFFF' if k % 2 else '#EEF2FF', r=2)
    c.set_source_rgba(0, 0, 0, 0.08); c.rectangle(x, y-2, 306, 4); c.fill()

MON_A = (640, 190, 520, 280)

def chat_screen(c, t, x, y, w, h):
    rect(c, x, y, w, h, '#F8FAFC')
    rect(c, x, y, w, 40, '#1D4ED8')
    c.select_font_face(CAPF, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(17)
    c.set_source_rgba(1, 1, 1, 1); c.move_to(x+16, y+27); c.show_text("Öğrenci Soruları")
    n_new = int(clamp((t-10.4)/0.55, 0, 5))
    c.set_font_size(13); c.move_to(x+w-70, y+26); c.show_text(f"{n_new} yeni")
    c.save(); c.rectangle(x, y+40, w, h-40); c.clip()
    # bubbles scroll up as new ones arrive
    rows = []
    for i in range(5):
        ti = 10.4 + i*0.55
        if t > ti: rows.append((i, ti))
    shift = 0
    hl = t > 13.6
    for k, (i, ti) in enumerate(reversed(rows)):
        yy = y + h - 52 - k*44 - (0 if hl else 0)
        a = eout(prog(t, ti, ti+0.3))
        xoff = (1-a)*-40
        bubble(c, x + 16 + xoff, yy, QUESTIONS[i], 16, a*(0.35 if hl else 1), av=i)
    c.restore()
    if hl:  # the question that stayed
        k = eout(prog(t, 13.6, 14.2))
        q = "Hocam, ben nerede eksiğim?"
        c.select_font_face(CAPF, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(22)
        tw = c.text_extents(q)[4] + 22*0.6*2 + c.text_extents('Elif: ')[4] + 22*0.25
        sc = lerp(0.6, 1.0, k)
        c.save(); c.translate(x + w/2, y + h/2 + 10); c.scale(sc, sc)
        c.set_operator(cairo.OPERATOR_ADD); glow(c, 0, 0, 220, '#FDE047', 0.35*k); c.set_operator(cairo.OPERATOR_OVER)
        bubble(c, -tw/2, -22, q, 22, k, av=2, hl=True)
        c.restore()

def seg_A(t):
    if t < 10.25:
        # 0–5.3 wide; 5.3–10 push in to the desk while questions pop out of the screen and phone
        k = ease(prog(t, 5.3, 9.9))
        s = lerp(lerp(1.0, 1.1, ease(t/5.3)), 1.9, k)
        cx = lerp(lerp(640, 700, ease(t/5.3)), 905, k); cy = lerp(lerp(360, 350, ease(t/5.3)), 330, k)
        cx = clamp(cx, 640/s, 1280-640/s); cy = clamp(cy, 360/s, 720-360/s)
        buzz = 1.0 if (t > 5.6 and (t*2.0) % 1 < 0.45) else 0.0
        def extra(cc):
            phone_on_desk(cc, t, buzz)
        sf = wide_night(t, s, cx, cy, clock_t=(11, 52 + int(t/3)), extra=extra)
        c = cairo.Context(sf)
        c.save(); c.translate(W/2, H/2); c.scale(s, s); c.translate(-cx, -cy)
        tiny_pencil(c, 1014, 389)
        # question bubbles floating up from the monitor and the phone
        for i in range(5):
            ti = 5.6 + i*0.62
            if t < ti: continue
            p = prog(t, ti, ti+3.2)
            a = min(eout(prog(t, ti, ti+0.25)), 1-prog(t, ti+2.6, ti+3.2))
            src = (900, 330) if i % 2 == 0 else (968, 384)
            side = -1 if i % 3 == 0 else 1
            bx = src[0] + side*(40 + 25*(i % 2)) - (95 if side < 0 else 0)
            by = src[1] - 30 - 95*eout(p) - 18*(i % 3)
            bubble(c, bx, by, QUESTIONS[i], 9, a, av=i)
        c.restore()
        ta = min(prog(t, 0.7, 1.1), 1-prog(t, 3.5, 3.9))
        if ta > 0:
            label(c, "K U R Ş U N   K A L E M", W/2, 44, 13, (0.98, 0.8, 0.08, ta), spacing=0.5)
            label(c, "Bir Okulun Hikâyesi", W/2, 72, 24, (1, 1, 1, ta))
        caption(c, t, CAPS_A)
        if t < 0.35: rect(c, 0, 0, W, H, (0.02, 0.03, 0.07, 1-prog(t, 0, 0.35)))
        if t > 9.95: rect(c, 0, 0, W, H, (0.02, 0.03, 0.07, prog(t, 9.95, 10.25)))
        return sf
    # close-up at desk level: the monitor with the questions, the pencil watching
    sf = from_np(closeup_bg_B()); c = cairo.Context(sf)
    x, y, w, h = MON_A
    c.set_operator(cairo.OPERATOR_ADD); glow(c, x+w/2, y+h/2, 460, '#60A5FA', 0.35); c.set_operator(cairo.OPERATOR_OVER)
    desk_closeup(c)
    paper_stack(c, 60, 505)
    coffee_mug(c, 565, 508, 2.2, t)
    rect(c, x+w/2-30, y+h, 60, 22, '#374151'); rect(c, x+w/2-90, y+h+18, 180, 10, '#1F2937', r=4)
    rect(c, x-12, y-12, w+24, h+24, '#0B0F19', r=10)
    chat_screen(c, t, x, y, w, h)
    L = 250
    up = ease(prog(t, 11.0, 11.7))
    ang = lerp(math.pi/2, 0, up)
    px = lerp(420, 470, up); py = lerp(492, 505, up) - 70*math.sin(math.pi*up)
    blink = 1.0 if (12.6 < t < 12.75 or 16.4 < t < 16.55) else 0.0
    if t < 14.8:
        look, mood = 1.0, ('wow' if t > 13.8 else 'smile')
    else:
        look, mood = lerp(1.0, -0.2, prog(t, 14.8, 15.3)), 'sad'
    mascot(c, px, py, ang, L, look=look, blink=blink, arms='down', tilt_face=look, mood=mood)
    caption(c, t, CAPS_A)
    if t < 10.55: rect(c, 0, 0, W, H, (0.02, 0.03, 0.07, 1-prog(t, 10.25, 10.55)))
    if t > 18.45: rect(c, 0, 0, W, H, (0.02, 0.03, 0.07, prog(t, 18.45, 18.8)))
    return sf

# ------------------------------------------------------------ segment B (34–40 s)
CAPS_B = [(34.75, 37.3, "O gece, o tek sorudan bir fikir doğdu."),
          (37.45, 39.95, "Kalem kâğıttan çıktı, ekrana atladı…")]

_bgB = None
def closeup_bg_B():
    global _bgB
    if _bgB is not None: return _bgB
    sf, c = surf_ctx()
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.05, 0.06, 0.15); g.add_color_stop_rgb(1, 0.08, 0.08, 0.18)
    c.set_source(g); c.paint()
    c.set_operator(cairo.OPERATOR_ADD)
    glow(c, 200, 260, 300, '#34D399', 0.18); glow(c, 80, 200, 200, '#8B5CF6', 0.18)
    c.set_operator(cairo.OPERATOR_OVER)
    for (bx, by, br, col) in [(160, 110, 26, '#5EEAD4'), (420, 80, 20, '#C4B5FD'), (90, 380, 18, '#5EEAD4')]:
        circle(c, bx, by, br, hexc(col, 0.3))
    _bgB = blur_np(to_np(sf), 60)
    return _bgB

MON = (700, 200, 440, 260)  # monitor screen rect in close-up

def draw_monitor(c, on):
    x, y, w, h = MON
    rect(c, x+w/2-30, y+h, 60, 22, '#374151'); rect(c, x+w/2-90, y+h+18, 180, 10, '#1F2937', r=4)
    rect(c, x-12, y-12, w+24, h+24, '#0B0F19', r=10)
    rect(c, x, y, w, h, '#0F172A')
    if on > 0:
        g = cairo.RadialGradient(x+w/2, y+h/2, 10, x+w/2, y+h/2, w*0.7)
        g.add_color_stop_rgba(0, 0.25, 0.45, 0.95, on); g.add_color_stop_rgba(1, 0.1, 0.2, 0.55, on)
        c.set_source(g); c.rectangle(x, y, w, h); c.fill()

def seg_B(t):
    sf = from_np(closeup_bg_B()); c = cairo.Context(sf)
    on = ease(prog(t, 35.9, 36.6))
    # zoom into the screen at the end
    z = ease(prog(t, 38.7, 39.8))
    sc = lerp(1.0, 3.2, z)
    x, y, w, h = MON
    fx, fy = x+w/2, y+h/2
    c.save()
    c.translate(lerp(W/2, W/2, z), lerp(H/2, H/2, z)); c.scale(sc, sc); c.translate(-lerp(W/2, fx, z), -lerp(H/2, fy, z))
    if on > 0:
        c.set_operator(cairo.OPERATOR_ADD); glow(c, fx, fy, 420, '#3B82F6', 0.45*on); c.set_operator(cairo.OPERATOR_OVER)
    desk_closeup(c)
    rect(c, 330, 492, 230, 10, '#FFFFFF', r=2); rect(c, 336, 484, 220, 9, '#EEF2FF', r=2)  # sheet of paper
    coffee_mug(c, 610, 506, 2.0, t)
    draw_monitor(c, on)
    L = 230
    if t < 37.4:
        px, py, ang, sc_p = 450, 486, 0.0, 1.0
        arms = 'up' if t > 35.4 else 'down'
        mood = 'wow' if t > 35.3 else 'smile'
        look = 0.0 if t < 36.0 else 1.0
        mascot(c, px, py, ang, L, look=look, arms=arms, mood=mood, glowa=prog(t, 35.25, 35.6))
        # light bulb
        if t > 35.2:
            k = eout(prog(t, 35.2, 35.55)); bx, by = px, py - L - 70
            c.save(); c.translate(bx, by); c.scale(k, k)
            c.set_operator(cairo.OPERATOR_ADD); glow(c, 0, 0, 90, '#FDE047', 0.6); c.set_operator(cairo.OPERATOR_OVER)
            circle(c, 0, 0, 26, '#FDE047'); rect(c, -12, 20, 24, 18, '#9CA3AF', r=3)
            c.set_source_rgba(*hexc('#FBBF24')); c.set_line_width(4); c.set_line_cap(cairo.LINE_CAP_ROUND)
            for k2 in range(7):
                a = math.pi + k2*math.pi/6
                c.move_to(38*math.cos(a), 38*math.sin(a)); c.line_to(52*math.cos(a), 52*math.sin(a)); c.stroke()
            c.restore()
    else:
        k = prog(t, 37.4, 38.5)
        ke = ease(k)
        px = lerp(450, fx, ke); py = lerp(486, fy + 40, ke) - 260*math.sin(math.pi*k)
        sc_p = lerp(1.0, 0.25, ke)
        ang = lerp(0, 2*math.pi + 0.0, ke)
        if k < 1:
            mascot(c, px, py, ang, L*sc_p, look=1.0, arms='up', mood='smile')
        # sparkle in the screen
        if t > 38.4:
            kk = prog(t, 38.4, 38.9)
            c.set_operator(cairo.OPERATOR_ADD)
            glow(c, fx, fy, 30 + 260*kk, '#FFFFFF', 0.9*(1-prog(t, 38.9, 39.6)))
            for i in range(10):
                a = i*0.63 + t; r = 30 + 140*kk
                circle(c, fx + r*math.cos(a), fy + r*0.6*math.sin(a), 4, (1, 0.9, 0.4, 1-kk))
            c.set_operator(cairo.OPERATOR_OVER)
    c.restore()
    # white flash like the original, then deep blue
    fl = prog(t, 38.55, 38.75) * (1-prog(t, 38.75, 39.3))
    if fl > 0: rect(c, 0, 0, W, H, (0.95, 0.96, 1.0, 0.85*fl))
    if t < 34.25: rect(c, 0, 0, W, H, (0.02, 0.04, 0.08, 1-prog(t, 34.0, 34.25)))
    caption(c, t, CAPS_B)
    return sf

# ------------------------------------------------------------ segment C (74.1–78.0 s)
CAPS_C = [(74.85, 77.95, "Ve Kürşat Bey, bu akşam erkenden evinde.")]

def seg_C(t):
    k = prog(t, 74.1, 78.0)
    s = lerp(1.05, 1.12, ease(k)); cx = clamp(700, 640/s, 1280-640/s); cy = clamp(lerp(345, 340, k), 360/s, 720-360/s)
    mon = t < 75.6
    stretch = ease(prog(t, 75.9, 76.6)) * (1-ease(prog(t, 77.3, 77.8)))
    sf = wide_night(t, s, cx, cy, mode='sunset', write=False, stretch=stretch, mon=mon, papers=False, clock_t=(18, 5))
    c = cairo.Context(sf)
    c.save(); c.translate(W/2, H/2); c.scale(s, s); c.translate(-cx, -cy)
    # the pencil on the desk, standing and waving
    mascot(c, 1022, 390, 0.0, 46, look=-0.6, arms='wave' if t > 75.4 else 'down', wave=prog(t, 75.4, 77.6))
    c.restore()
    caption(c, t, CAPS_C)
    return sf

# ------------------------------------------------------------ render
SEGS = {'A': (0.0, 570, seg_A, None, 570), 'B': (34.0, 180, seg_B, 1019, 1200), 'C': (74.1, 117, seg_C, 2222, 2340)}
XF = 0.3  # crossfade with the original at each joint (s)

def render_frame(seg, i):
    t0, n, fn, pre, post = SEGS[seg]
    t = t0 + i/FPS
    a = to_np(fn(t))
    if pre is not None and i < XF*FPS:
        a = cv2.addWeighted(load_ref_c(pre), 1-i/(XF*FPS), a, i/(XF*FPS), 0)
    j = n-1-i
    if j < XF*FPS:
        a = cv2.addWeighted(load_ref_c(post), 1-j/(XF*FPS), a, j/(XF*FPS), 0)
    return a

_refc = {}
def load_ref_c(n):
    if n not in _refc: _refc[n] = load_ref(n)
    return _refc[n]

if __name__ == '__main__':
    if sys.argv[1] == 'still':
        for arg in sys.argv[2:]:
            seg, ts = arg.split(':'); t0 = SEGS[seg][0]
            i = int(round((float(ts)-t0)*FPS))
            cv2.imwrite(f'st_{seg}_{ts}.png', render_frame(seg, i)[:, :, :3])
    else:
        seg = sys.argv[2]; out = sys.argv[3]
        n = SEGS[seg][1]
        p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
        for i in range(n):
            p.stdin.write(render_frame(seg, i).tobytes())
        p.stdin.close(); sys.exit(p.wait())
