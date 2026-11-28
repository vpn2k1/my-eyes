"""Prepare platform sizes from the imagegen source; run with python3.11."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
BRAND = ROOT / 'assets/branding'
STORE = ROOT / 'store/google-play/graphics'
NAVY = '#141E35'
source = Image.open(BRAND / 'logo_source.png').convert('RGBA')
# Ignore near-transparent speckles around the generated mark when fitting it.
mask = source.getchannel('A').point(lambda a: 255 if a > 128 else 0)
mark = source.crop(mask.getbbox())

def fitted(size, width):
    canvas = Image.new('RGBA', size)
    scaled = mark.resize((width, round(width * mark.height / mark.width)), Image.Resampling.LANCZOS)
    canvas.alpha_composite(scaled, ((size[0] - scaled.width)//2, (size[1] - scaled.height)//2))
    return canvas

foreground = fitted((1024, 1024), 600)
foreground.save(BRAND / 'icon_foreground.png')
mono = Image.new('RGBA', foreground.size, 'white')
mono.putalpha(foreground.getchannel('A'))
mono.save(BRAND / 'icon_monochrome.png')
icon = Image.new('RGBA', (1024, 1024), NAVY)
icon.alpha_composite(fitted((1024, 1024), 780))
icon.convert('RGB').save(BRAND / 'icon_master.png')
icon.convert('RGB').resize((512, 512), Image.Resampling.LANCZOS).save(STORE / 'icon-512.png')
fitted((768, 768), 470).save(BRAND / 'splash_android12.png')
fitted((720, 480), 580).save(BRAND / 'splash_logo.png')
fitted((1024, 768), 920).save(BRAND / 'logo.png')

banner = Image.new('RGB', (1024, 500), NAVY)
banner.paste(fitted((440, 400), 370), (560, 50), fitted((440, 400), 370))
draw = ImageDraw.Draw(banner)
font = '/System/Library/Fonts/Supplemental/Arial.ttf'
bold = '/System/Library/Fonts/Supplemental/Arial Bold.ttf'
draw.text((64, 140), 'My Eyes', font=ImageFont.truetype(bold, 72), fill='#FFFFFF')
draw.text((68, 237), 'Explore color vision', font=ImageFont.truetype(font, 30), fill='#B9D6FF')
draw.rounded_rectangle((68, 304, 135, 311), radius=3, fill='#56B8FF')
draw.rounded_rectangle((146, 304, 213, 311), radius=3, fill='#FFBC52')
banner.save(STORE / 'feature-graphic.png')
# Assert the deliverables required by the listing and adaptive icon mask.
assert Image.open(STORE / 'icon-512.png').size == (512, 512)
assert (STORE / 'icon-512.png').stat().st_size < 1024 * 1024
assert banner.size == (1024, 500)
assert foreground.getbbox()[0] >= 170
print('Prepared branding and store graphics; size/safe-zone checks passed.')
