#!/usr/bin/env python3
"""P258 offline negative controls: manufactured image is NOT historical evidence."""
import hashlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from PIL import Image
sys.path.insert(0,str(Path(__file__).parent))
import 历推P258_明刊原图采集及双读防伪门禁_chatgpt as gate

class GateTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        im=Image.new('RGB',(1200,1500),'white')
        stream=io.BytesIO();im.save(stream,'JPEG');cls.fixture=stream.getvalue()
        cls.details=gate.image_metadata(cls.fixture)
    def test_index_mapping(self):
        p=gate.build_plan()
        self.assertEqual([(r['global_scan'],r['book_scan']) for r in p['targets']],[(242,113),(243,114),(244,115)])
        self.assertTrue(all(r['S1']=='BLOCKED' for r in p['targets']))
    def test_html_or_truncated_rejected(self):
        for content in [b'<html>200 OK</html>',b'\xff\xd8\xffincomplete']:
            with self.subTest(content=content),self.assertRaises(ValueError):gate.image_metadata(content)
    def test_image_dimensions(self):
        self.assertEqual(self.details['width'],1200)
        self.assertEqual(self.details['format'],'JPEG')
        small=Image.new('RGB',(60,90),'white');s=io.BytesIO();small.save(s,'JPEG')
        with self.assertRaisesRegex(ValueError,'too small'):gate.image_metadata(s.getvalue())
    def create_fixture(self,root):
        p=gate.build_plan()
        p['targets'][0]['image_sha256']=self.details['sha256']
        file=root/'mock_source.jpg';file.write_bytes(self.fixture)
        p['targets'][0]['requests']=[{'verified_image':True,'local_file':str(file)}]
        gate.atomic_save(root/'source_manifest.json',p)
        return file
    def test_review_blindness_and_byte_integrity(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t)
            with self.assertRaisesRegex(RuntimeError,'No verified'):gate.review_command(root,242)
            src=self.create_fixture(root)
            with self.assertRaisesRegex(RuntimeError,'PENDING'):gate.review_command(root,242)
            r={key:'UNKNOWN' for key in gate.REVIEW_FIELDS}
            r.update(verified_image_sha256=self.details['sha256'],seen_pixels=True,
                     independent_blind_review=True,reader_id='reader-A')
            gate.atomic_save(root/'242-reader1.json',r)
            r2=dict(r,reader_id='reader-B');gate.atomic_save(root/'242-reader2.json',r2)
            verdict=gate.review_command(root,242)
            self.assertFalse(any(verdict.values()),'Two UNKNOWN values must not agree as real characters')
            r2['birth_year']='丙申';gate.atomic_save(root/'242-reader2.json',r2)
            self.assertFalse(gate.review_command(root,242)['birth_year'])
            r2['reader_id']='reader-A';gate.atomic_save(root/'242-reader2.json',r2)
            with self.assertRaisesRegex(RuntimeError,'distinct'):gate.review_command(root,242)
            src.write_bytes(b'edited after hashing')
            with self.assertRaisesRegex(RuntimeError,'changed'):gate.review_command(root,242)

if __name__=='__main__': unittest.main(verbosity=2)
