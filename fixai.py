"""Rewrites the AI-scene texts in the original video (44.0–54.2 s):
AI only speeds the process up; every question is the teacher's work."""
import subprocess, sys, numpy as np, cv2, cairocffi as cairo

V = "/mnt/user-data/uploads/03fb82b9-kursunkalem-hikaye_1.mp4"
W, H, FPS = 1280, 720, 30
F0, F1 = 1320, 1621          # frames replaced: [F0, F1)
FONT = "DM Sans"

CAPS = [((44.05, 46.68), (335, 944), "Yapay zekâ yalnızca süreci hızlandırıyor."),
        ((47.05, 50.38), (277, 1002), "Her soruyu öğretmen yazıyor, düzeltiyor ve onaylıyor."),
        ((50.75, 53.42), (323, 956), "Çünkü burada her şey, öğretmenin eseri.")]
HEAD = (51.22, 54.05)
HBOX = (760, 36, 1080, 116)   # x0, y0, x1, y1
PILL_RGB = (78/255, 80/255, 94/255)

def measure(c, s, size):
    c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    return c.text_extents(s)[4]

def rrect(c, x, y, w, h, r):
    c.new_path()
    c.arc(x+w-r, y+r, r, -1.5708, 0); c.arc(x+w-r, y+h-r, r, 0, 1.5708)
    c.arc(x+r, y+h-r, r, 1.5708, 3.1416); c.arc(x+r, y+r, r, 3.1416, 4.7124); c.close_path()

def process(rgb, t):
    bgra = np.dstack([rgb[:, :, ::-1], np.full((H, W), 255, np.uint8)]).copy()
    # headline: remove the old text, write the new one
    hb = bgra[HBOX[1]:HBOX[3], HBOX[0]:HBOX[2], :3]
    lum = hb.astype(np.int16).min(2)
    mask = (lum < np.median(lum) - 35).astype(np.uint8)*255
    head_a = 0.0
    if HEAD[0] - 0.1 <= t <= HEAD[1] and mask.mean() > 2:
        head_a = min(1.0, (mask > 0).mean()/0.12)
        mask = cv2.dilate(mask, np.ones((5, 5), np.uint8))
        bgra[HBOX[1]:HBOX[3], HBOX[0]:HBOX[2], :3] = cv2.inpaint(np.ascontiguousarray(hb), mask, 6, cv2.INPAINT_TELEA)
    surf = cairo.ImageSurface.create_for_data(bytearray(bgra.tobytes()), cairo.FORMAT_RGB24, W, H)
    c = cairo.Context(surf)
    if HEAD[0] <= t <= HEAD[1] and head_a > 0:
        for s, y, col in (("Yapay zekâ hızlandırır,", 66, (17/255, 24/255, 39/255)), ("eser öğretmenin.", 103, (29/255, 78/255, 216/255))):
            w = measure(c, s, 30); c.set_source_rgba(*col, head_a); c.move_to(918 - w/2, y); c.show_text(s)
    for (a, b), (x0, x1), s in CAPS:
        if a <= t <= b:
            tw = measure(c, s, 27)
            w = max(x1 - x0 + 12, tw + 48); cx = (x0 + x1)/2
            rrect(c, cx - w/2, 596, w, 61, 11); c.set_source_rgb(*PILL_RGB); c.fill()
            c.set_source_rgb(1, 1, 1); c.move_to(cx - tw/2, 635); c.show_text(s)
    surf.flush()
    out = np.ndarray((H, W, 4), np.uint8, surf.get_data()).copy()
    return out

if __name__ == '__main__':
    mode = sys.argv[1]
    dec = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-i', V, '-vf', f'select=between(n\\,{F0}\\,{F1-1})', '-vsync', '0',
                            '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    if mode == 'still':
        want = [int(round(float(x)*FPS)) for x in sys.argv[2:]]
    else:
        enc = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                                '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', sys.argv[2]], stdin=subprocess.PIPE)
    n = F0
    while n < F1:
        b = dec.stdout.read(W*H*3)
        if len(b) < W*H*3: break
        rgb = np.frombuffer(b, np.uint8).reshape(H, W, 3)
        if mode == 'still':
            if n in want:
                cv2.imwrite(f'ai_fix_{n}.png', process(rgb, n/FPS)[:, :, :3])
        else:
            enc.stdin.write(process(rgb, n/FPS).tobytes())
        n += 1
    if mode != 'still':
        enc.stdin.close(); print('frames', n-F0); sys.exit(enc.wait())
