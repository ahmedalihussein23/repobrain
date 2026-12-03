import tempfile,unittest
from pathlib import Path
from repobrain.core import index_repository,search
class TestIndex(unittest.TestCase):
 def test_indexes_symbols_without_importing_code(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/'app.py'; p.write_text('import os\nclass Engine:\n def run(self): pass\n',encoding='utf-8')
   idx=index_repository(d); self.assertEqual(idx['python_files'],1); self.assertEqual(idx['root'],'.'); self.assertEqual(search(idx,'engine')[0]['name'],'Engine')
 def test_empty_query_rejected(self):
  with self.assertRaises(ValueError): search({'files':[]},' ')
