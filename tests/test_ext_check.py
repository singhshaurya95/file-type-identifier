import os
import sys
import tempfile
import unittest
from src.ext_check import check_file, SIGNATURES

class TestFileID(unittest.TestCase):
    def setUp(self):
        self.test_dir = tempfile.mkdtemp()

    def tearDown(self):
        import shutil
        shutil.rmtree(self.test_dir)

    def test_jpeg_detection(self):
        jpeg_path = os.path.join(self.test_dir, 'test.jpg')
        with open(jpeg_path, 'wb') as f:
            f.write(b'\xff\xd8\xff')

        # Mock the input/output
        sys.argv = ['ext_check.py']
        with open(os.devnull, 'w') as devnull:
            sys.stdout = devnull
            check_file(jpeg_path)
            sys.stdout = sys.__stdout__

if __name__ == '__main__':
    unittest.main()