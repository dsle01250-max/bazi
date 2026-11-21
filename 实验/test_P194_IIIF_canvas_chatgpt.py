import importlib.util, unittest
from pathlib import Path
spec = importlib.util.spec_from_file_location('iiif', str(Path(__file__).with_name('P194_IIIF_canvas精确映射与来源门禁_chatgpt.py')))
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

class TestMapping(unittest.TestCase):
    def make(self, version, n=137):
        if version==2:
            return {'@type':'sc:Manifest','sequences':[{'canvases':[
                {'@id': f'https://test.example/c/{i}', 'label':str(i), 'images':[{'resource': {'@id':f'https://test.example/i/{i}.jpg'}}]}
                for i in range(1,n+1)]}]}
        return {'type':'Manifest','items':[
            {'id':f'https://test.example/c/{i}', 'label':{'en':[str(i)]}, 'items':[{'items':[{'body':{'id':f'https://test.example/i/{i}.jpg'}}]}]}
            for i in range(1,n+1)]}
    def test_v2_exact_66(self):
        r=m.map_image(self.make(2));self.assertEqual((r['lower_volume_number'],r['canvas_index_zero_based'],r['image_uri']), (66,65,'https://test.example/i/66.jpg'))
        self.assertFalse(r['pixel_verified'])
    def test_v3_exact_66(self):
        r=m.map_image(self.make(3));self.assertEqual(r['canvas_label'],'66');self.assertTrue(r['image_uri'].endswith('/66.jpg'))
    def test_bad_length(self):
        with self.assertRaises(m.EvidenceError):m.map_image(self.make(2,136))
    def test_missing_image(self):
        c=self.make(2);c['sequences'][0]['canvases'][65]['images']=[]
        with self.assertRaises(m.EvidenceError):m.map_image(c)
    def test_no_guess_without_valid_version(self):
        with self.assertRaises(m.EvidenceError):m.map_image({'canvases':[]})
    def test_bad_uri(self):
        c=self.make(3);c['items'][65]['items'][0]['items'][0]['body']['id']='http://test.example/i'
        with self.assertRaises(m.EvidenceError):m.map_image(c)
    def test_lower_boundary(self):
        r=m.map_image(self.make(3),global_index=130)
        self.assertEqual(r['lower_volume_number'],1)
    def test_first_volume_rejected(self):
        with self.assertRaises(m.EvidenceError):m.map_image(self.make(3),global_index=129)

if __name__=='__main__':unittest.main(verbosity=2)
