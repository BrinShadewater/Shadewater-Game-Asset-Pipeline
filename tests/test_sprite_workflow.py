import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from PIL import Image, ImageDraw

SCRIPTS = Path(__file__).resolve().parents[1] / 'skills/sprite-animation-maker/scripts'


class SpriteWorkflowTests(unittest.TestCase):
    def run_tool(self, tool, *args):
        return subprocess.run([sys.executable, str(SCRIPTS/tool), *map(str,args)], capture_output=True, text=True)

    def make_fixture(self, root):
        image = Image.new('RGBA', (48, 24))
        draw = ImageDraw.Draw(image)
        draw.rectangle((6,6,17,18), fill='green')
        draw.rectangle((30,5,41,18), fill='green')
        image.save(root/'strip.png')
        result = self.run_tool('slice_strip.py','--input',root/'strip.png','--output-dir',root/'frames',
                               '--frame-width',24,'--frame-height',24,'--frames',2,'--state','idle',
                               '--fps',12,'--one-shot','--manifest',root/'final/manifest.json')
        self.assertEqual(result.returncode,0,result.stderr)
        return root/'final/manifest.json'

    def test_sliced_manifest_works_after_relocation(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp)/'original'
            root.mkdir()
            self.make_fixture(root)
            relocated=Path(temp)/'relocated'
            shutil.move(root,relocated)
            manifest=relocated/'final/manifest.json'
            data=json.loads(manifest.read_text())
            self.assertEqual(data['states'][0]['fps'],12)
            self.assertFalse(data['states'][0]['loop'])
            self.assertFalse(Path(data['states'][0]['frameFiles'][0]).is_absolute())
            result=self.run_tool('validate_sprite_manifest.py','--manifest',manifest)
            self.assertEqual(result.returncode,0,result.stderr+result.stdout)
            result=self.run_tool('make_contact_sheet.py','--manifest',manifest,'--output',relocated/'sheet.png')
            self.assertEqual(result.returncode,0,result.stderr)
            with Image.open(relocated/'sheet.png') as image:
                self.assertGreater(image.width,48)

    def test_contact_sheet_preserves_existing_outputs_and_rejects_bad_scale(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp)
            manifest=self.make_fixture(root)
            output=root/'sheet.png'
            output.write_bytes(b'accepted revision')
            result=self.run_tool('make_contact_sheet.py','--manifest',manifest,'--output',output)
            self.assertNotEqual(result.returncode,0)
            self.assertEqual(output.read_bytes(),b'accepted revision')
            result=self.run_tool('make_contact_sheet.py','--manifest',manifest,'--output',root/'new.png','--scale',0)
            self.assertNotEqual(result.returncode,0)
            self.assertFalse((root/'new.png').exists())

    def test_validator_rejects_duplicate_states_and_invalid_playback(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp)
            manifest=self.make_fixture(root)
            data=json.loads(manifest.read_text())
            data['states'][0]['fps']=0
            data['states'][0]['loop']='yes'
            data['states'].append(dict(data['states'][0]))
            manifest.write_text(json.dumps(data),encoding='utf-8')
            result=self.run_tool('validate_sprite_manifest.py','--manifest',manifest)
            self.assertNotEqual(result.returncode,0)
            errors=json.loads(result.stdout)['errors']
            self.assertTrue(any('duplicate' in error for error in errors))
            self.assertTrue(any('fps' in error for error in errors))
            self.assertTrue(any('loop' in error for error in errors))

    def test_empty_frame_fails_even_with_zero_minimum(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp)
            manifest=self.make_fixture(root)
            Image.new('RGBA',(24,24)).save(root/'frames/idle_000.png')
            result=self.run_tool('validate_sprite_manifest.py','--manifest',manifest,'--min-coverage',0)
            self.assertNotEqual(result.returncode,0)
            self.assertTrue(any('empty' in e for e in json.loads(result.stdout)['errors']))

    def test_slicer_rejects_manifest_frame_collision_before_writing(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp)
            Image.new('RGBA',(16,16),'red').save(root/'source.png')
            result=self.run_tool('slice_strip.py','--input',root/'source.png','--output-dir',root/'frames',
                                 '--frame-width',16,'--frame-height',16,'--frames',1,'--state','idle',
                                 '--manifest',root/'frames/idle_000.png')
            self.assertNotEqual(result.returncode,0)
            self.assertFalse((root/'frames').exists())


if __name__ == '__main__':
    unittest.main()
