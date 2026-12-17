import cairocffi as cairo, math, sys, subprocess

W, H, FPS = 1280, 720, 30
DUR = 39.0
FONT = "Poppins"

def hexc(h, a=1.0):
    h = h.lstrip('#')
    return (int(h[0:2], 16)/255, int(h[2:4], 16)/255, int(h[4:6], 16)/255, a)

YEL = '#FACC15'; NAVY = '#111827'; BLUE = '#1D4ED8'; RED = '#DC2626'

def clamp(x, a=0, b=1): return max(a, min(b, x))
def ease(x):
    x = clamp(x); return x*x*(3-2*x)
def eout(x):
    x = clamp(x); return 1-(1-x)**3
def lerp(a, b, k): return a+(b-a)*k
def prog(t, a, b): return clamp((t-a)/(b-a))

def rect(c, x, y, w, h, col, r=0):
    c.set_source_rgba(*hexc(col) if isinstance(col, str) else col)
    if r:
        c.new_path()
        c.arc(x+w-r, y+r, r, -math.pi/2, 0); c.arc(x+w-r, y+h-r, r, 0, math.pi/2)
        c.arc(x+r, y+h-r, r, math.pi/2, math.pi); c.arc(x+r, y+r, r, math.pi, 1.5*math.pi)
        c.close_path()
    else:
        c.rectangle(x, y, w, h)
    c.fill()

def poly(c, pts, col):
    c.set_source_rgba(*hexc(col) if isinstance(col, str) else col)
    c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.close_path(); c.fill()

def circle(c, x, y, r, col):
    c.set_source_rgba(*hexc(col) if isinstance(col, str) else col)
    c.arc(x, y, r, 0, 2*math.pi); c.fill()

def glow(c, x, y, r, col, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    rr, gg, bb, _ = hexc(col)
    g.add_color_stop_rgba(0, rr, gg, bb, a)
    g.add_color_stop_rgba(1, rr, gg, bb, 0)
    c.set_source(g); c.arc(x, y, r, 0, 2*math.pi); c.fill()

def text(c, s, x, y, size, col, bold=True, align='left'):
    c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)
    ext = c.text_extents(s)
    if align == 'center': x -= ext[4]/2
    c.set_source_rgba(*hexc(col) if isinstance(col, str) else col)
    c.move_to(x, y); c.show_text(s)
    return ext[4]

def expr(c, parts, x, y, size, col, reveal=1.0):
    """parts: list of (text, sup). draws with optional left-to-right reveal; returns (width, reveal_x)"""
    c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    total = 0
    for s, sup in parts:
        c.set_font_size(size*0.55 if sup else size); total += c.text_extents(s)[4] + (2 if sup else 0)
    rx = x + total*reveal
    c.save(); c.rectangle(x-10, y-size*1.5, rx-x+10, size*2.2); c.clip()
    cx = x
    for s, sup in parts:
        c.set_font_size(size*0.55 if sup else size)
        c.set_source_rgba(*hexc(col))
        c.move_to(cx + (2 if sup else 0), y - (size*0.45 if sup else 0)); c.show_text(s)
        cx += c.text_extents(s)[4] + (2 if sup else 0)
    c.restore()
    return total, rx

WRONG = [("−2", 0), ("2", 1), (" = 4", 0)]
RIGHT = [("−2", 0), ("2", 1), (" = −4", 0)]

# ---------------------------------------------------------------- pencil mascot
def pencil(c, x, y, ang, L, awake=0.0, blink=0.0, cap=None, wave=0.0, glowa=0.0, smile=1.0):
    """x,y = graphite tip; pencil extends 'up' in local space; ang in radians"""
    Wd = L*0.24
    c.save(); c.translate(x, y); c.rotate(ang)
    if glowa > 0:
        glow(c, 0, -L*0.5, L*0.9, '#FDE68A', 0.55*glowa)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    lw = max(2, L*0.025)
    # arms (behind body)
    if awake > 0:
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(lw*1.3)
        c.set_source_rgba(*hexc(NAVY, awake))
        c.move_to(-Wd/2, -L*0.45); c.line_to(-Wd/2-L*0.12, -L*0.32); c.stroke()
        a = -0.9 - 0.5*math.sin(wave*math.pi*6) if wave > 0 else 0.4
        sx, sy = Wd/2, -L*0.47
        ex, ey = sx + L*0.16*math.cos(a), sy + L*0.16*math.sin(a)
        c.move_to(sx, sy); c.line_to(ex, ey); c.stroke()
        circle(c, ex, ey, lw*1.4, hexc(NAVY, awake))
        circle(c, -Wd/2-L*0.12, -L*0.32, lw*1.4, hexc(NAVY, awake))
    # tip cone
    tipH = L*0.2
    poly(c, [(0, 0), (-Wd/2, -tipH), (Wd/2, -tipH)], '#F2C893')
    poly(c, [(0, 0), (-Wd*0.17, -tipH*0.33), (Wd*0.17, -tipH*0.33)], '#374151')
    # body
    rect(c, -Wd/2, -L*0.86, Wd, L*0.86-tipH, YEL)
    rect(c, -Wd/2, -L*0.86, Wd*0.22, L*0.86-tipH, '#EAB308')
    rect(c, Wd*0.28, -L*0.86, Wd*0.22, L*0.86-tipH, '#FDE047')
    # band + eraser
    rect(c, -Wd/2-1, -L*0.92, Wd+2, L*0.06, '#9CA3AF')
    rect(c, -Wd/2-1, -L*0.905, Wd+2, L*0.012, '#6B7280')
    rect(c, -Wd/2, -L*1.0, Wd, L*0.08+2, '#F9A8D4', r=Wd*0.12)
    # outline
    c.set_line_width(lw); c.set_source_rgba(*hexc(NAVY))
    c.move_to(0, 0); c.line_to(-Wd/2, -tipH); c.line_to(-Wd/2, -L*0.99); c.line_to(Wd/2, -L*0.99)
    c.line_to(Wd/2, -tipH); c.close_path(); c.stroke()
    # face
    ey_ = -L*0.62
    if awake > 0:
        open_ = awake*(1-blink)
        for dx in (-Wd*0.2, Wd*0.2):
            circle(c, dx, ey_, Wd*0.15, hexc('#FFFFFF', awake))
            c.save(); c.translate(dx, ey_); c.scale(1, max(0.08, open_))
            circle(c, Wd*0.03, 0, Wd*0.085, hexc(NAVY, awake)); c.restore()
            circle(c, dx+Wd*0.06, ey_-Wd*0.05*open_, Wd*0.03, hexc('#FFFFFF', awake*open_))
        c.set_line_width(lw); c.set_source_rgba(*hexc(NAVY, awake))
        c.arc(0, -L*0.53, Wd*0.16*smile+0.01, 0.15*math.pi, 0.85*math.pi); c.stroke()
        circle(c, -Wd*0.33, -L*0.55, Wd*0.07, hexc('#FB7185', 0.6*awake))
        circle(c, Wd*0.33, -L*0.55, Wd*0.07, hexc('#FB7185', 0.6*awake))
    else:
        c.set_line_width(lw*0.8); c.set_source_rgba(*hexc(NAVY, 0.5))
        for dx in (-Wd*0.2, Wd*0.2):
            c.move_to(dx-Wd*0.1, ey_); c.line_to(dx+Wd*0.1, ey_); c.stroke()
    # graduation cap
    if cap is not None:
        cy = -L*1.0 - cap
        c.save(); c.translate(0, cy)
        rect(c, -Wd*0.42, -Wd*0.22, Wd*0.84, Wd*0.3, NAVY)
        poly(c, [(-Wd*0.95, -Wd*0.25), (0, -Wd*0.55), (Wd*0.95, -Wd*0.25), (0, Wd*0.02)], '#1E3A8A')
        c.set_line_width(lw*0.8); c.set_source_rgba(*hexc(NAVY))
        c.move_to(-Wd*0.95, -Wd*0.25); c.line_to(0, -Wd*0.55); c.line_to(Wd*0.95, -Wd*0.25); c.line_to(0, Wd*0.02); c.close_path(); c.stroke()
        c.set_source_rgba(*hexc(YEL)); c.set_line_width(lw*0.9)
        c.move_to(0, -Wd*0.27); c.line_to(Wd*0.7, -Wd*0.2); c.line_to(Wd*0.72, Wd*0.25); c.stroke()
        circle(c, Wd*0.72, Wd*0.28, lw*1.6, YEL)
        c.restore()
    c.restore()

# ---------------------------------------------------------------- the room (wide)
BOOKC = ['#B91C1C', '#1E40AF', '#F59E0B', '#065F46', '#7C3AED', '#E5E7EB', '#92400E', '#0EA5E9', '#DB2777', '#4B5563']

def books(c, x0, y0, x1, seed):
    x = x0; i = seed
    while x < x1-6:
        w = 7 + (i*37 % 9); h = 36 + (i*53 % 14)
        if x+w > x1: break
        rect(c, x, y0-h, w, h, BOOKC[i % len(BOOKC)])
        x += w + 1; i += 1

def aquarium(c, x, y, w, h, t, nfish, seed):
    rect(c, x, y, w, h, '#5EEAD4')
    g = cairo.LinearGradient(0, y, 0, y+h)
    g.add_color_stop_rgba(0, 0.55, 0.95, 0.75, 0.9); g.add_color_stop_rgba(1, 0.1, 0.55, 0.45, 0.95)
    c.set_source(g); c.rectangle(x, y, w, h); c.fill()
    rect(c, x, y+h-8, w, 8, '#D6B98C')
    for k in range(4):  # plants
        px = x + w*(0.15+0.22*k)
        c.set_source_rgba(*hexc('#15803D', 0.9)); c.set_line_width(4)
        c.move_to(px, y+h-6); c.curve_to(px-8+6*math.sin(t*1.3+k), y+h*0.6, px+8, y+h*0.4, px+3*math.sin(t+k), y+h*0.25); c.stroke()
    for k in range(nfish):
        ph = t*0.5 + k*1.7 + seed
        fx = x + w*(0.5 + 0.38*math.sin(ph)); fy = y + h*(0.35+0.15*k) + 3*math.sin(t*2+k)
        d = 1 if math.cos(ph) > 0 else -1
        c.save(); c.translate(fx, fy); c.scale(d, 1)
        c.set_source_rgba(*hexc('#F97316')); c.save(); c.scale(1, 0.55); c.arc(0, 0, 7, 0, 2*math.pi); c.restore(); c.fill()
        poly(c, [(-6, 0), (-12, -4), (-12, 4)], '#F97316'); c.restore()
    for k in range(6):  # bubbles
        ph = (t*0.35 + k*0.17 + seed*0.3) % 1
        bx = x + w*(0.1+0.15*k) + 2*math.sin(t*3+k)
        circle(c, bx, y+h-10-(h-14)*ph, 2.2, (1, 1, 1, 0.7*(1-ph)))
    c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(2); c.rectangle(x, y, w, h); c.stroke()
    rect(c, x-2, y-5, w+4, 6, '#1F2937')

def room(c, t, desk_note=True, pencil_on_desk=True, orb=None, hook=None, mode='night', clock=False):
    # back wall
    rect(c, 0, 0, W, 540, '#D8CCAE')
    rect(c, 0, 0, W, 22, '#EFE8D6'); rect(c, 0, 22, W, 6, '#C9BC9C')
    # left wall (perspective strip)
    poly(c, [(0, 0), (210, 30), (210, 545), (0, 600)], '#CFC2A3')
    # window + lace curtain
    poly(c, [(10, 30), (190, 50), (190, 500), (10, 540)], '#A78BFA')
    poly(c, [(10, 30), (190, 50), (190, 500), (10, 540)], (0.98, 0.97, 0.95, 0.82))
    c.set_source_rgba(0.85, 0.82, 0.78, 0.8); c.set_line_width(1.5)
    for k in range(9):
        xx = 20 + k*20; c.move_to(xx, 35+k*2); c.line_to(xx, 520-k*4); c.stroke()
    for k in range(10):  # lace scallops
        xx = 18 + k*18
        c.arc(xx, 330 - k*2, 9, 0, math.pi); c.stroke()
        c.arc(xx, 360 - k*2, 6, 0, 2*math.pi); c.stroke()
    # radiator hint
    rect(c, 60, 470, 120, 40, '#E5E7EB')
    # floor
    rect(c, 0, 540, W, H-540, '#C58A4E')
    c.set_source_rgba(0.55, 0.33, 0.15, 0.35); c.set_line_width(1.5)
    for k in range(1, 12):
        yy = 540 + k*16
        c.move_to(0, yy); c.line_to(W, yy); c.stroke()
    rect(c, 0, 532, W, 10, '#EFE8D6')
    # rug
    poly(c, [(40, 720), (130, 640), (720, 640), (700, 720)], '#6B7280')
    c.set_source_rgba(0.8, 0.8, 0.82, 0.4); c.set_line_width(2)
    for k in range(7):
        xx = 170 + k*75; c.move_to(xx, 650); c.line_to(xx+30, 680); c.line_to(xx, 710); c.line_to(xx-30, 680); c.close_path(); c.stroke()
    # small cabinet + small aquarium
    rect(c, 222, 395, 78, 145, '#F3F4F6'); rect(c, 222, 465, 78, 3, '#D1D5DB')
    aquarium(c, 226, 330, 70, 62, t, 1, 3)
    # cat scratching post + bed
    rect(c, 240, 600, 70, 10, '#E5E7EB'); rect(c, 262, 490, 18, 112, '#B08856')
    c.set_source_rgba(0.45, 0.3, 0.15, 0.5); c.set_line_width(1)
    for k in range(18): c.move_to(262, 494+k*6); c.line_to(280, 497+k*6); c.stroke()
    circle(c, 300, 612, 6, '#EC4899')
    c.save(); c.translate(385, 592); c.scale(1, 0.38); circle(c, 0, 0, 58, '#1E3A8A'); circle(c, 0, -8, 42, '#334155'); c.restore()
    # white cat curled up in the bed
    OUTL = '#CBD5E1'
    c.save(); c.translate(385, 580); c.scale(1, 0.55); circle(c, 0, 0, 31.5, OUTL); circle(c, 0, 0, 30, '#FFFFFF'); c.restore()
    c.set_source_rgba(*hexc(OUTL)); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(362, 588); c.curve_to(372, 598, 398, 598, 410, 588); c.stroke()
    c.set_source_rgba(1, 1, 1, 1); c.set_line_width(3.5); c.move_to(362, 588); c.curve_to(372, 598, 398, 598, 410, 588); c.stroke()
    circle(c, 409, 570, 14.5, OUTL); circle(c, 409, 570, 13.5, '#FFFFFF')   # round Scottish Fold head
    for sg in (-1, 1):  # small ears folded forward, lying flat on the head
        c.save(); c.translate(409 + sg*7, 558.5); c.rotate(sg*0.35)
        c.save(); c.scale(1, 0.6); circle(c, 0, 0, 5.2, OUTL); circle(c, 0, 0, 4.4, '#FFFFFF'); c.restore()
        c.set_source_rgba(*hexc('#F9A8D4')); c.set_line_width(1.2); c.move_to(-2.5, 0.8); c.curve_to(-1, 2, 1, 2, 2.5, 0.8); c.stroke()
        c.restore()
    c.set_source_rgba(0.35, 0.38, 0.45, 0.9); c.set_line_width(1.4)
    c.arc(404, 572, 2.8, 0.15, 3.0); c.stroke(); c.arc(414, 572, 2.8, 0.15, 3.0); c.stroke()
    circle(c, 409, 576, 1.4, '#F9A8D4')
    # dark grey cat in loaf position (paws tucked under) on the floor
    G, GD, GL = '#4B5563', '#374151', '#6B7280'
    c.save(); c.translate(196, 608)
    c.save(); c.scale(1, 0.2); circle(c, 0, 0, 30, (0, 0, 0, 0.25)); c.restore()
    rect(c, -26, -27, 46, 28, G, r=13)                                  # loaf body
    c.save(); c.translate(-6, -20); c.scale(1, 0.35); circle(c, 0, 0, 14, GL); c.restore()  # soft back highlight
    c.set_source_rgba(*hexc(GD)); c.set_line_width(1.8); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(3): c.move_to(-14 + k*8, -26); c.curve_to(-15 + k*8, -20, -13 + k*8, -16, -14 + k*8, -12); c.stroke()  # stripes
    c.set_source_rgba(*hexc(G)); c.set_line_width(6)
    c.move_to(-22, -3); c.curve_to(-14, 4, 6, 4, 14, -1); c.stroke()     # tail wrapped along the front
    circle(c, 20, -28, 13.5, G)                                          # round Scottish Fold head
    for sg in (-1, 1):  # folded ears
        c.save(); c.translate(20 + sg*7, -39.5); c.rotate(sg*0.35)
        c.save(); c.scale(1, 0.6); circle(c, 0, 0, 5.2, GD); circle(c, 0, 0, 4.4, G); c.restore()
        c.set_source_rgba(*hexc('#F9A8D4', 0.9)); c.set_line_width(1.2); c.move_to(-2.5, 0.8); c.curve_to(-1, 2, 1, 2, 2.5, 0.8); c.stroke()
        c.restore()
    for dx in (14.5, 25.5):  # big round owl eyes
        circle(c, dx, -29, 3.4, '#BEF264'); circle(c, dx, -29, 1.9, '#111827'); circle(c, dx+0.9, -30, 0.7, '#FFFFFF')
    circle(c, 20, -24, 1.3, '#F9A8D4')
    c.set_source_rgba(0.85, 0.87, 0.9, 0.7); c.set_line_width(0.8)
    for sg in (-1, 1):
        c.move_to(20 + sg*3, -24); c.line_to(20 + sg*13, -26); c.stroke(); c.move_to(20 + sg*3, -23); c.line_to(20 + sg*13, -22); c.stroke()
    c.restore()
    # bookshelf
    rect(c, 330, 155, 175, 395, '#C69C6D')
    for k in range(5):
        y0 = 175 + k*74
        rect(c, 340, y0, 155, 66, '#8B6A47')
        books(c, 344, y0+66, 491 if k != 2 else 440, k*5)
        if k == 2: circle(c, 470, y0+50, 12, '#E5E7EB')
    rect(c, 330, 150, 175, 8, '#B88A5A')
    poly(c, [(380, 150), (395, 100), (440, 100), (425, 150)], '#A16207')
    poly(c, [(388, 144), (400, 108), (432, 108), (420, 144)], '#1E3A8A')
    rect(c, 345, 134, 38, 16, '#38BDF8')
    rect(c, 470, 52, 4, 4, '#A16207'); c.set_source_rgba(*hexc('#A16207')); c.set_line_width(4)
    c.move_to(430, 80); c.line_to(540, 72); c.stroke()
    # TV on wall
    rect(c, 560, 140, 205, 118, '#0B0F19', r=3); rect(c, 566, 146, 193, 106, '#111827')
    c.set_source_rgba(1, 1, 1, 0.06); c.move_to(566, 146); c.line_to(640, 146); c.line_to(590, 252); c.line_to(566, 252); c.close_path(); c.fill()
    # dresser + big aquarium
    rect(c, 520, 352, 210, 250, '#F3F4F6')
    for k in range(4):
        yy = 360 + k*60
        rect(c, 526, yy, 198, 54, '#E5E7EB'); rect(c, 605, yy+24, 40, 5, '#374151')
    aquarium(c, 524, 285, 202, 64, t, 3, 0)
    # wall clock-ish circle
    if clock:
        circle(c, 1095, 118, 22, '#F9FAFB'); c.set_source_rgba(*hexc(NAVY)); c.set_line_width(2); c.arc(1095,118,22,0,2*math.pi); c.stroke()
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for ang_, ln, lw_ in ((clock[0], 11, 3), (clock[1], 16, 2)):
            c.set_line_width(lw_); c.move_to(1095,118); c.line_to(1095+ln*math.sin(ang_), 118-ln*math.cos(ang_)); c.stroke()
    else:
        circle(c, 1095, 118, 14, '#EFE8D6')
    # desk
    rect(c, 745, 390, 345, 12, '#F9FAFB'); rect(c, 745, 400, 345, 4, '#D1D5DB')
    c.set_source_rgba(*hexc('#C08A50')); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for a, b in [((775, 404), (745, 630)), ((1060, 404), (1090, 630)), ((800, 404), (812, 560)), ((1035, 404), (1022, 560))]:
        c.move_to(*a); c.line_to(*b); c.stroke()
    # monitor
    rect(c, 805, 300, 190, 86, '#0B0F19', r=4); rect(c, 893, 384, 14, 8, '#374151')
    rect(c, 875, 388, 50, 3, '#374151')
    # mic + lamp
    rect(c, 1035, 335, 10, 55, '#1F2937'); rect(c, 1030, 318, 20, 24, '#111827', r=6)
    circle(c, 935, 380, 8, '#A78BFA')
    if desk_note:
        poly(c, [(948, 391), (1006, 391), (1012, 386), (954, 386)], '#FFFFFF')
    if pencil_on_desk:
        c.set_source_rgba(*hexc(YEL)); c.set_line_width(3); c.move_to(1012, 389); c.line_to(1032, 387); c.stroke()
    if hook: hook(c)
    # chair
    c.set_source_rgba(*hexc('#9CA3AF')); c.set_line_width(6)
    c.move_to(905, 560); c.line_to(905, 640); c.stroke()
    for dx in (-60, -25, 25, 60):
        c.move_to(905, 640); c.line_to(905+dx, 668); c.stroke(); circle(c, 905+dx, 672, 6, '#111827')
    poly(c, [(820, 345), (985, 345), (995, 520), (830, 520)], '#1F2937')
    c.set_source_rgba(0.55, 0.6, 0.68, 0.5); c.set_line_width(2)
    for k in range(9):
        yy = 365 + k*17; c.move_to(845, yy); c.curve_to(880, yy+8, 930, yy+8, 975, yy); c.stroke()
    rect(c, 812, 525, 190, 36, '#1E3A5F', r=14)
    c.set_source_rgba(*hexc('#E5E7EB')); c.set_line_width(7)
    c.move_to(815, 470); c.line_to(800, 470); c.line_to(812, 530); c.stroke()
    c.move_to(995, 470); c.line_to(1010, 470); c.line_to(998, 530); c.stroke()
    # sofas (foreground)
    rect(c, -30, 455, 180, 220, '#7C6650', r=26); rect(c, -20, 470, 160, 120, '#E7E0CF', r=20)
    c.save(); c.translate(70, 480); c.rotate(-0.2); rect(c, -45, -30, 90, 60, '#F5F1E6', r=14)
    for k in range(5): circle(c, -30+k*15, -5+4*(k % 2), 5, '#C2410C')
    c.restore()
    rect(c, 1080, 560, 260, 200, '#1F2937', r=30); rect(c, 1150, 540, 200, 120, '#3F2A1E', r=24)
    if mode == 'night':
        rect(c, 0, 0, W, H, (0.07, 0.06, 0.2, 0.30))
        c.set_operator(cairo.OPERATOR_ADD)
        flick = 0.04*math.sin(t*2.3)
        glow(c, 625, 315, 260, '#34D399', 0.33+flick)
        glow(c, 260, 360, 150, '#22D3EE', 0.25)
        glow(c, 100, 280, 260, '#8B5CF6', 0.28)
        glow(c, 935, 380, 70, '#A78BFA', 0.35)
        c.set_operator(cairo.OPERATOR_OVER)
    else:
        rect(c, 0, 0, W, H, (1.0, 0.55, 0.25, 0.14))
        c.set_operator(cairo.OPERATOR_ADD)
        glow(c, 100, 260, 520, '#FB923C', 0.35)
        glow(c, 100, 200, 220, '#FDE68A', 0.35)
        glow(c, 625, 315, 160, '#34D399', 0.12)
        c.set_operator(cairo.OPERATOR_OVER)
    if orb is not None:
        ox, oy, oa = orb
        c.set_operator(cairo.OPERATOR_ADD)
        glow(c, ox, oy, 70, '#6EE7B7', 0.7*oa); glow(c, ox, oy, 22, '#FFFFFF', 0.9*oa)
        c.set_operator(cairo.OPERATOR_OVER)

# ---------------------------------------------------------------- desk close-up
NB = (330, 130, 560, 420)  # notebook x,y,w,h

def closeup(c, t, wrong_strike=0.0, right_rev=0.0, rule_rev=(0.0, 0.0), extra=None):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, 0.82, 0.81, 0.86); g.add_color_stop_rgb(1, 0.93, 0.92, 0.9)
    c.set_source(g); c.rectangle(0, 0, W, H); c.fill()
    rect(c, 0, 660, W, 60, '#C08A50'); rect(c, 0, 656, W, 6, '#E5E7EB')
    # monitor foot + mic base + phone
    rect(c, 930, -20, 220, 70, '#1F2937', r=18); rect(c, 1010, -30, 60, 40, '#111827')
    c.save(); c.translate(1150, 560); c.scale(1, 0.5); circle(c, 0, 0, 70, '#111827'); c.restore()
    rect(c, 1140, 390, 20, 170, '#1F2937')
    c.save(); c.translate(150, 500); c.rotate(0.15); rect(c, -60, -110, 120, 220, '#0F172A', r=16); rect(c, -52, -100, 104, 200, '#1E293B', r=10); c.restore()
    # notebook
    x, y, w, h = NB
    rect(c, x+10, y+14, w, h, (0, 0, 0, 0.15), r=8)
    rect(c, x, y, w, h, '#FFFFFF', r=8)
    c.set_source_rgba(0.55, 0.7, 0.95, 0.55); c.set_line_width(1.5)
    for k in range(1, 11):
        yy = y + 40 + k*36; c.move_to(x+10, yy); c.line_to(x+w-10, yy); c.stroke()
    c.set_source_rgba(0.95, 0.4, 0.4, 0.6); c.move_to(x+60, y+6); c.line_to(x+60, y+h-6); c.stroke()
    for k in range(13):
        c.set_source_rgba(*hexc('#6B7280')); c.set_line_width(3)
        cx = x+30+k*41; c.arc(cx, y, 9, math.pi*0.9, math.pi*2.1); c.stroke()
    out = {}
    wx, wy = x+90, y+200
    lines = [("Merhaba!", 82, BLUE), ("Ben Kurşun Kalem, burada doğdum.", 24, NAVY)]
    revs = [right_rev, rule_rev[0]]
    for i, (st, sz, col) in enumerate(lines):
        rv = revs[i]
        if rv <= 0: continue
        ly = wy + i*110
        c.save()
        c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(sz)
        tw = c.text_extents(st)[4]
        c.rectangle(wx-5, ly-sz*1.2, tw*rv+5, sz*1.6); c.clip()
        text(c, st, wx, ly, sz, col)
        c.restore()
        out['pen'] = (wx + tw*rv, ly)
    # aquarium light from left
    c.set_operator(cairo.OPERATOR_ADD)
    glow(c, -80, 300, 600, '#34D399', 0.22 + 0.03*math.sin(t*2))
    c.set_operator(cairo.OPERATOR_OVER)
    rect(c, 0, 0, W, H, (0.07, 0.06, 0.2, 0.10))
    return out

# ---------------------------------------------------------------- captions
CAPS = [(0.6, 5.6, "Gece yarısı."),
        (8.4, 12.8, "Masada sıradan bir kurşun kalem duruyordu."),
        (14.3, 18.3, "Akvaryumun ışığı süzüldü ve masaya doğru uçtu…"),
        (19.6, 25.8, "…ve Kurşun Kalem uyandı."),
        (26.3, 32.8, "İlk işi, dünyaya merhaba demek oldu.")]

def caption(c, t):
    for a, b, s in CAPS:
        if a <= t <= b:
            al = min(prog(t, a, a+0.4), 1-prog(t, b-0.4, b))
            c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(32)
            tw = c.text_extents(s)[4]
            rect(c, W/2-tw/2-28, 628, tw+56, 58, (0.07, 0.09, 0.15, 0.82*al), r=29)
            text(c, s, W/2, 667, 32, (1, 1, 1, al), align='center')

def title_card(c, t):
    rect(c, 0, 0, W, H, YEL)
    k = eout(prog(t, 34.0, 34.8))
    c.save(); c.translate(0, 30*(1-k))
    c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(20)
    s = "KURŞUN KALEM NEREDE DOĞDU?"; tw = c.text_extents(s)[4]
    rect(c, 110, 200, tw+40, 42, NAVY, r=21); text(c, s, 130, 228, 20, YEL)
    text(c, "Kurşun Kalem", 110, 330, 66, NAVY)
    text(c, "bu odada doğdu.", 110, 410, 66, '#1E3A8A')
    text(c, "Hoş geldin! Haydi birlikte öğrenelim.", 112, 470, 28, NAVY, bold=False)
    c.restore()
    hop = abs(math.sin((t-34)*3))*12*(1-prog(t, 36.5, 37))
    pencil(c, 980, 600-hop, 0.06*math.sin(t*2), 400, awake=1, blink=1.0 if 36.8 < t < 36.95 else 0, cap=0, wave=prog(t, 35, 37.5))

# ---------------------------------------------------------------- timeline
def cam(c, s, cx, cy):
    c.translate(W/2, H/2); c.scale(s, s); c.translate(-cx, -cy)

def wide_layer(t, s, cx, cy, orb=None):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    cam(c, s, cx, cy); room(c, t, orb=orb); return surf

PEN_L = 240

def frame(t):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    if t < 8.0:
        if t < 6: s = lerp(1.0, 1.12, ease(t/6)); cx, cy = lerp(640, 680, ease(t/6)), 360
        else:
            k = ease(prog(t, 6, 8)); s = lerp(1.12, 5.0, k); cx = lerp(680, 985, k); cy = lerp(360, 390, k)
        c.set_source_surface(wide_layer(t, s, cx, cy)); c.paint()
        if t > 7.2:
            l2 = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c2 = cairo.Context(l2)
            closeup(c2, t); pencil(c2, 1060, 600, -1.9, PEN_L)
            c.set_source_surface(l2); c.paint_with_alpha(ease(prog(t, 7.2, 8.0)))
    elif t < 13.0:
        closeup(c, t, wrong_strike=eout(prog(t, 10.0, 11.0))); pencil(c, 1060, 600, -1.9, PEN_L)
    elif t < 19.0:
        s, cx, cy = 1.7, 820, 340
        orb = None
        if t > 14.2:
            k = prog(t, 14.2, 18.4)
            sx, sy, ex, ey = 625, 310, 1022, 386
            ox = lerp(sx, ex, ease(k)); oy = lerp(sy, ey, ease(k)) - 150*math.sin(math.pi*k)
            orb = (ox, oy + 4*math.sin(t*8), min(1, prog(t, 14.2, 14.7)))
        c.set_source_surface(wide_layer(t, s, cx, cy, orb)); c.paint()
        if t < 14.0:
            l2 = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c2 = cairo.Context(l2)
            closeup(c2, t, wrong_strike=1); pencil(c2, 1060, 600, -1.9, PEN_L)
            c.set_source_surface(l2); c.paint_with_alpha(1-ease(prog(t, 13, 14)))
        if t > 18.3:
            rect(c, 0, 0, W, H, (1, 1, 0.9, ease(prog(t, 18.3, 19.0))))
    elif t < 26.0:
        closeup(c, t, wrong_strike=1)
        up = ease(prog(t, 20.2, 21.6))
        x = lerp(1060, 1040, up); y = lerp(600, 640, up) - 60*math.sin(math.pi*up)
        ang = lerp(-1.9, 0, up)
        awake = ease(prog(t, 21.6, 22.0))
        blink = 1.0 if 23.6 < t < 23.75 else 0.0
        capoff = None
        if t > 22.4:
            kk = prog(t, 22.4, 23.1); capoff = 300*(1-eout(kk)) - 10*math.sin(math.pi*prog(t, 23.1, 23.4))
        wave = prog(t, 24.0, 25.8)
        pencil(c, x, y, ang, PEN_L, awake=awake, blink=blink, cap=capoff, wave=wave,
               glowa=1-prog(t, 19.0, 22.5) + 0.0)
        rect(c, 0, 0, W, H, (1, 1, 0.9, 1-ease(prog(t, 19.0, 19.8))))
    elif t < 34.0:
        rr = ease(prog(t, 27.2, 29.6))
        r1 = prog(t, 29.9, 32.4); r2 = 0
        out = closeup(c, t, wrong_strike=1, right_rev=rr, rule_rev=(r1, r2))
        if t < 27.2:
            k = ease(prog(t, 26.0, 27.2))
            tx, ty = NB[0]+90, NB[1]+200
            x = lerp(1040, tx, k); y = lerp(640, ty, k) - 140*math.sin(math.pi*k); ang = lerp(0, 0.45, k)
        elif t < 32.7:
            px, py = out.get('pen', (NB[0]+90, NB[1]+200))
            x = px + 2; y = py - 6 + 4*math.sin(t*40); ang = 0.45
        else:
            k = ease(prog(t, 32.7, 33.3))
            px, py = out['pen']
            x = lerp(px+2, 1050, k); y = lerp(py-6, 620, k) - 80*math.sin(math.pi*k); ang = lerp(0.45, 0, k)
        pencil(c, x, y, ang, PEN_L, awake=1, blink=1.0 if 29.0 < t < 29.15 else 0, cap=0,
               wave=prog(t, 33.2, 34.0) if t > 33.2 else 0)
        if t > 33.2:
            l2 = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c2 = cairo.Context(l2)
            title_card(c2, t); c.set_source_surface(l2); c.paint_with_alpha(ease(prog(t, 33.2, 34.0)))
    else:
        title_card(c, t)
        if t > 38.2: rect(c, 0, 0, W, H, (0, 0, 0, ease(prog(t, 38.2, 39.0))))
    caption(c, t)
    surf.flush()
    return surf

if __name__ == '__main__':
    if sys.argv[1] == 'still':
        for ts in sys.argv[2:]:
            frame(float(ts)).write_to_png(f'still_{ts}.png')
    else:
        out = sys.argv[2]
        p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
        n = int(DUR*FPS)
        for i in range(n):
            p.stdin.write(bytes(frame(i/FPS).get_data()))
        p.stdin.close(); sys.exit(p.wait())
