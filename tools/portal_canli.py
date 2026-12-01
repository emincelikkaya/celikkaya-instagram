"""Canlı portal ekranı reels'i: telefon çerçevesinde kayan malik ekranı + başlıklar.
Kullanım: python3 render.py <cikti.mp4> [--preview onizleme.png]
"""
import math
import subprocess
import sys
from PIL import Image, ImageDraw, ImageFont

D = '/home/claude/canli/'
T = '/home/claude/celikkaya-instagram/tools/'
W, H, FPS = 1080, 1920, 30
INK, CREAM, GOLD, MUTED = (21, 22, 22), (246, 242, 236), (203, 170, 127), (168, 164, 156)
DUR = 28.8

f = [Image.open(D + f'f{i}.png').convert('RGB') for i in range(3)]
HEADER = f[0].crop((0, 0, 390, 101))
# Belge koordinatında sayfa: çerçeve k, kaydırma s_k ile belge [s_k+101, s_k+844] aralığını gösterir
page = Image.new('RGB', (390, 2244), (244, 243, 240))
page.paste(f[0].crop((0, 0, 390, 844)), (0, 0))
page.paste(f[1].crop((0, 144, 390, 844)), (0, 844))
page.paste(f[2].crop((0, 144, 390, 844)), (0, 1544))
MAXS = 2244 - 844

SW = 500
SC = SW / 390
SH = round(844 * SC)
PX, PY = (W - SW) // 2, 490
BZ = 18

page_s = page.resize((SW, round(2244 * SC)), Image.LANCZOS)
head_s = HEADER.resize((SW, round(101 * SC)), Image.LANCZOS)
mask = Image.new('L', (SW, SH), 0)
ImageDraw.Draw(mask).rounded_rectangle((0, 0, SW - 1, SH - 1), 46, fill=255)

R = lambda s: ImageFont.truetype(T + 'fonts/Rajdhani-Bold.ttf', s)
RS = lambda s: ImageFont.truetype(T + 'fonts/Rajdhani-SemiBold.ttf', s)
def L(s, wght=500):
    ft = ImageFont.truetype(T + 'fonts/LibreFranklin-VF.ttf', s)
    try:
        ft.set_variation_by_axes([wght])
    except Exception:
        pass
    return ft

logo = Image.open(T + 'logo-acik.png').convert('RGBA')
logo = logo.resize((round(logo.width * 92 / logo.height), 92), Image.LANCZOS)

# sahneler: (başlangıç, kaydırma, başlık, vurgu kelimesi, alt metin)
SCENES = [
    (0.0, 0, 'İnşaat ne aşamada?', 'ne aşamada?', 'Cevap telefonunuzda.'),
    (3.0, 0, 'İlerleme yüzdesi ve şu anki iş', 'şu anki iş', 'Malik girişiyle tek bakışta.'),
    (7.2, 330, 'Her adım, tarihiyle', 'tarihiyle', 'Yıkım sürecinin 9 adımı tek listede.'),
    (11.4, 700, 'Ruhsat süreci de burada', 'burada', 'Proje onaylarından yapı ruhsatına.'),
    (15.6, 1000, 'Sıradaki işler belli', 'belli', 'Biten, devam eden, bekleyen adımlar.'),
    (19.8, MAXS, 'Şantiyeden son gelişmeler', 'son gelişmeler', 'Her yeni gelişme ekrana düşer.'),
]
OUTRO = 24.0


def ease(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


def scene_at(t):
    k = 0
    for i, s in enumerate(SCENES):
        if t >= s[0]:
            k = i
    return k


def scroll_at(t):
    k = scene_at(t)
    cur = SCENES[k][1]
    prev = SCENES[k - 1][1] if k else 0
    return prev + (cur - prev) * ease((t - SCENES[k][0]) / 1.1), (t - SCENES[k][0]) < 1.1 and cur != prev


def wrap(d, text, font, maxw):
    words, lines, line = text.split(), [], ''
    for w in words:
        test = (line + ' ' + w).strip()
        if d.textlength(test, font=font) <= maxw:
            line = test
        else:
            lines.append(line)
            line = w
    lines.append(line)
    return lines


def draw_title(d, text, accent, x, y, size, alpha):
    font = R(size)
    lines = wrap(d, text, font, W - 2 * x)
    acc = set(accent.split())
    for li, line in enumerate(lines):
        cx = x
        for w in line.split():
            col = GOLD if w in acc else CREAM
            col = tuple(int(c * alpha + INK[i] * (1 - alpha)) for i, c in enumerate(col))
            d.text((cx, y + li * size * 1.0), w, font=font, fill=col)
            cx += d.textlength(w + ' ', font=font)
    return y + len(lines) * size * 1.0


def frame(t):
    img = Image.new('RGB', (W, H), INK)
    d = ImageDraw.Draw(img)
    if t < OUTRO:
        k = scene_at(t)
        st, _, title, acc, sub = SCENES[k]
        lt = t - st
        a = ease(lt / 0.45)
        d.text((80, 96), 'MALİK PORTALI · CANLI EKRAN', font=R(36), fill=GOLD)
        # kayıt noktası
        if int(t * 2) % 2 == 0:
            d.ellipse((W - 128, 102, W - 104, 126), fill=(214, 64, 52))
        d.text((W - 96, 96), 'CANLI', font=R(36), fill=CREAM)
        yy = draw_title(d, title, acc, 80, 160 + (1 - a) * 30, 96, a)
        d.text((80, yy + 14), sub, font=L(40, 500), fill=tuple(int(c * a + INK[i] * (1 - a)) for i, c in enumerate(MUTED)))
        # telefon
        d.rounded_rectangle((PX - BZ, PY - BZ, PX + SW + BZ, PY + SH + BZ), 62, fill=(44, 45, 45), outline=(70, 71, 71), width=3)
        s, moving = scroll_at(t)
        top = round((s + 101) * SC)
        scr = Image.new('RGB', (SW, SH))
        scr.paste(page_s.crop((0, top, SW, top + SH - head_s.height)), (0, head_s.height))
        scr.paste(head_s, (0, 0))
        sd = ImageDraw.Draw(scr, 'RGBA')
        # parmak izi: kaydırma sırasında yukarı kayan dokunma noktası
        if moving:
            p = (t - st) / 1.1
            fy = SH * 0.72 - SH * 0.35 * ease(p)
            sd.ellipse((SW * 0.62 - 34, fy - 34, SW * 0.62 + 34, fy + 34), fill=(21, 22, 22, 70), outline=(255, 255, 255, 200), width=4)
        # ilk iki sahnede yüzde halkasını vurgula
        if k == 1:
            pulse = 0.5 + 0.5 * math.sin(lt * 5)
            box = [round(v * SC) for v in (24, 222, 380, 330)]
            sd.rounded_rectangle(box, 26, outline=GOLD + (int(150 + 100 * pulse),), width=6)
        img.paste(scr, (PX, PY), mask)
        d.text((W // 2, PY + SH + BZ + 36), 'Örnek proje ile gösterilmiştir', font=L(28, 400), fill=MUTED, anchor='mt')
        # alt bant
        d.rectangle((0, H - 120, W, H), fill=(14, 15, 15))
        d.line((0, H - 120, W, H - 120), fill=GOLD, width=4)
        img.paste(logo, (80, H - 106), logo)
        d.text((W - 80, H - 60), '@celikkayamulk', font=RS(38), fill=CREAM, anchor='rm')
    else:
        lt = t - OUTRO
        a = ease(lt / 0.5)
        y0 = 560 + (1 - a) * 40
        draw_title(d, 'Şeffaf dönüşüm, cebinizde.', 'cebinizde.', 80, y0, 120, a)
        items = ['portal.celikkayamulk.com', 'Projelerimizdeki her malike açık.', 'Süreç, ödemeler ve belgeler tek ekranda.']
        for i, it in enumerate(items):
            b = ease((lt - 0.7 - i * 0.35) / 0.35)
            y = 900 + i * 76
            col = tuple(int(c * b + INK[j] * (1 - b)) for j, c in enumerate(CREAM))
            d.rectangle((80, y + 16, 96, y + 32), fill=tuple(int(c * b + INK[j] * (1 - b)) for j, c in enumerate(GOLD)))
            d.text((120 + (1 - b) * 40, y), it, font=L(44, 500), fill=col)
        b = ease((lt - 1.9) / 0.3)
        pulse = 1 + max(0, math.sin((lt - 2) * 6)) * 0.04 if lt > 2 else 1
        if b > 0:
            bw, bh = 520 * pulse * b, 104 * pulse * b
            d.rectangle((80, 1180, 80 + bw, 1180 + bh), fill=GOLD)
            if b > 0.9:
                d.text((80 + bw / 2, 1180 + bh / 2), 'PORTALA GİRİN', font=R(56), fill=INK, anchor='mm')
        d.rectangle((0, H - 150, W, H), fill=(14, 15, 15))
        d.line((0, H - 150, W, H - 150), fill=GOLD, width=4)
        img.paste(logo, (80, H - 121), logo)
        d.text((W - 80, H - 75), '@celikkayamulk', font=RS(40), fill=CREAM, anchor='rm')
    return img


if __name__ == '__main__':
    if '--preview' in sys.argv:
        ts = [1.5, 5, 9, 13.5, 17.6, 22, 27]
        fr = [frame(t).resize((270, 480)) for t in ts]
        out = Image.new('RGB', (270 * len(fr), 480))
        for i, x in enumerate(fr):
            out.paste(x, (i * 270, 0))
        out.save(sys.argv[sys.argv.index('--preview') + 1])
        sys.exit()
    out = sys.argv[1]
    audio = sys.argv[2]
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-i', audio, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k',
                          '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)):
        p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close()
    p.wait()
