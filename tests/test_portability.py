import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ENV = ROOT/'skills/game-environment-assets/scripts'
SPRITE = ROOT/'skills/sprite-animation-maker/scripts'


class PortabilityTests(unittest.TestCase):
    def command(self, script, *args):
        return subprocess.run([sys.executable, str(script), *map(str,args)], capture_output=True, text=True)

    def test_cleanup_preserves_rectangular_canvas_and_refuses_overwrite(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp)
            Image.new('RGBA', (23, 37), '#334455').save(path/'source.png')
            result = self.command(ENV/'clean_asset.py', path/'source.png', path/'out.png')
            self.assertEqual(result.returncode, 0, result.stderr)
            with Image.open(path/'out.png') as image:
                self.assertEqual(image.size, (23,37))
            before = (path/'out.png').read_bytes()
            self.assertNotEqual(self.command(ENV/'clean_asset.py', path/'source.png', path/'out.png').returncode, 0)
            self.assertEqual(before, (path/'out.png').read_bytes())

    def test_slicer_rejects_invalid_geometry_and_existing_output(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp)
            Image.new('RGBA',(32,16),'red').save(path/'strip.png')
            args = ['--input',path/'strip.png','--output-dir',path/'frames','--frame-width',16,'--frame-height',16,'--state','idle']
            self.assertNotEqual(self.command(SPRITE/'slice_strip.py',*args,'--frames',0).returncode,0)
            self.assertNotEqual(self.command(SPRITE/'slice_strip.py',*args,'--frames',3).returncode,0)
            self.assertEqual(self.command(SPRITE/'slice_strip.py',*args,'--frames',2).returncode,0)
            before=(path/'frames/idle_000.png').read_bytes()
            self.assertNotEqual(self.command(SPRITE/'slice_strip.py',*args,'--frames',2).returncode,0)
            self.assertEqual(before,(path/'frames/idle_000.png').read_bytes())

    def test_source_audit_uses_explicit_root_and_detects_tampering(self):
        with tempfile.TemporaryDirectory() as temp:
            path=Path(temp)
            Image.new('RGBA',(16,16),'blue').save(path/'source.png')
            records=[{'id':'test','source':'source.png','sha256':hashlib.sha256((path/'source.png').read_bytes()).hexdigest(),'stage':'fixture'}]
            (path/'sources.json').write_text(json.dumps(records),encoding='utf-8')
            result=self.command(ENV/'audit_sources.py',path/'sources.json',path/'review','--root',path)
            self.assertEqual(result.returncode,0,result.stderr)
            Image.new('RGBA',(16,16),'green').save(path/'source.png')
            self.assertNotEqual(self.command(ENV/'audit_sources.py',path/'sources.json',path/'review2','--root',path).returncode,0)
            self.assertFalse((path/'review2').exists())

    def test_registration_rejects_opaque_alpha(self):
        with tempfile.TemporaryDirectory() as temp:
            path=Path(temp)
            Image.new('RGBA',(16,16),'blue').save(path/'source.png')
            result=self.command(ENV/'register_alpha_silhouette.py',path/'source.png',path/'registration.json')
            self.assertNotEqual(result.returncode,0)
            self.assertFalse((path/'registration.json').exists())


if __name__ == '__main__':
    unittest.main()
