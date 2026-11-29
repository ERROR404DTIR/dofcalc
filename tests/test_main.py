import sys,unittest,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from main import calculate
class Tests(unittest.TestCase):
 def test_standard_setup(self):
    r=calculate(50,2.8,3000,.029)
    self.assertGreater(r["hyperfocal_mm"],30000); self.assertLess(r["near_mm"],3000); self.assertGreater(r["far_mm"],3000)
 def test_invalid_values(self):
    with self.assertRaises(ValueError): calculate(50,0,3000,.03)
 def test_focus_too_close(self):
    with self.assertRaises(ValueError): calculate(50,2,40,.03)
 def test_far_limit_can_be_infinite(self):
    r=calculate(50,2,100000,.03); self.assertTrue(math.isinf(r["far_mm"]))
if __name__=="__main__": unittest.main()
