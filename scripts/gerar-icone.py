"""Gera scripts/voz.ico: microfone branco sobre fundo arredondado (para o atalho da área de trabalho)."""
import pathlib
from PIL import Image, ImageDraw

S = 1024  # desenha grande e reduz, para bordas suaves
img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
d = ImageDraw.Draw(img)

# fundo: gradiente vertical roxo -> azul, com cantos arredondados
grad = Image.new("RGBA", (S, S))
gd = ImageDraw.Draw(grad)
top, bottom = (124, 58, 237), (37, 99, 235)
for y in range(S):
    t = y / (S - 1)
    gd.line([(0, y), (S, y)], fill=tuple(int(a + (b - a) * t) for a, b in zip(top, bottom)) + (255,))
mask = Image.new("L", (S, S), 0)
ImageDraw.Draw(mask).rounded_rectangle([40, 40, S - 40, S - 40], radius=220, fill=255)
img.paste(grad, (0, 0), mask)

white = (255, 255, 255, 255)
w = 56  # espessura das linhas
# cápsula do microfone
d.rounded_rectangle([392, 190, 632, 600], radius=120, fill=white)
# suporte em U
d.arc([282, 330, 742, 730], start=0, end=180, fill=white, width=w)
d.line([(282 + w // 2, 530), (282 + w // 2, 520)], fill=white, width=w)
# haste e base
d.rectangle([512 - w // 2, 725, 512 + w // 2, 830], fill=white)
d.rounded_rectangle([392, 810, 632, 862], radius=26, fill=white)

out = pathlib.Path(__file__).with_name("voz.ico")
img.save(out, sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
img.resize((256, 256), Image.LANCZOS).save(out.with_suffix(".png"))
print(out)
