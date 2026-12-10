import unittest
from hn_upgrade.pipeline import normalize, unique, safe_cell, publish
from tempfile import TemporaryDirectory
from pathlib import Path

class PipelineTests(unittest.TestCase):
    def test_missing(self):
        r=normalize(dict(type='story',id=1,title='Example'))
        self.assertIsNone(r['score']); self.assertIsNone(r['comments'])
    def test_invalid(self):
        self.assertIsNone(normalize(dict(type='story',id=1,title='Example',dead=True)))
    def test_domain(self):
        r=normalize(dict(type='story',id=2,title='Test',url='https://example.org/a',score=5,descendants=0))
        self.assertEqual(r['domain'],'example.org'); self.assertEqual(r['comments'],0)
    def test_dedup(self):
        self.assertEqual(len(unique([{'id':1},{'id':1}])),1)
    def test_formula(self):
        self.assertEqual(safe_cell('=1+1'),"'=1+1")
    def test_empty_preserves(self):
        with TemporaryDirectory() as d:
            p=Path(d); f=p/'stories.json'; f.write_text('old')
            with self.assertRaises(ValueError): publish([], 'api', p)
            self.assertEqual(f.read_text(),'old')
if __name__=='__main__': unittest.main()
