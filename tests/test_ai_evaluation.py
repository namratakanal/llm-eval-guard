import sys,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).parents[1]/"src"))
from ai_testing.evaluate import run
def test_all(): assert all(ok for _,ok,_ in run())
