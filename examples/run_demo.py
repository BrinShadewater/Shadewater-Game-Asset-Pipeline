"""Offline processing demo using synthetic fixtures, not production artwork."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]


def run(output):
    output = output.resolve()
    output.mkdir(parents=True, exist_ok=False)
    environment = ROOT / 'skills/game-environment-assets/scripts'
    sprites = ROOT / 'skills/sprite-animation-maker/scripts'

    def command(script, *args):
        subprocess.run([sys.executable, str(script), *map(str, args)], check=True)

    raw = Image.new('RGBA', (48, 40), '#f0f0f0')
    draw = ImageDraw.Draw(raw)
    draw.rectangle((8, 8, 39, 31), fill='#364656')
    draw.rectangle((18, 16, 29, 23), fill='#fafafa')
    raw.save(output / 'synthetic-prop.png')
    command(environment / 'clean_asset.py', output/'synthetic-prop.png', output/'cleaned-prop.png')
    command(environment / 'register_alpha_silhouette.py', output/'cleaned-prop.png', output/'registration.json', '--simplify', 0)
    strip = Image.new('RGBA', (128, 32))
    draw = ImageDraw.Draw(strip)
    for index, rise in enumerate([0, 1, 2, 1]):
        x = index * 32
        draw.rectangle((x+10, 10-rise, x+21, 24), fill='#69c9ab')
    strip.save(output / 'synthetic-strip.png')
    command(sprites/'slice_strip.py', '--input', output/'synthetic-strip.png', '--output-dir', output/'frames', '--frame-width', 32, '--frame-height', 32, '--frames', 4, '--state', 'idle', '--manifest', output/'manifest.json')
    command(sprites/'validate_sprite_manifest.py', '--manifest', output/'manifest.json')
    command(sprites/'make_contact_sheet.py', '--manifest', output/'manifest.json', '--output', output/'sprite-contact-sheet.png')
    records = [{'id':name, 'source':name+'.png', 'sha256':hashlib.sha256((output/(name+'.png')).read_bytes()).hexdigest(), 'stage':'synthetic-fixture'} for name in ['synthetic-prop','synthetic-strip']]
    (output/'sources.json').write_text(json.dumps(records, indent=2), encoding='utf-8')
    command(environment/'audit_sources.py', output/'sources.json', output/'source-review', '--root', output)
    (output/'README.txt').write_text('Synthetic processing fixtures only. No visual or engine acceptance is implied.\n', encoding='utf-8')
    print(f'Demo completed: {output}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    run(parser.parse_args().output)
