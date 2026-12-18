import sys,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).parent))
from ai_testing.evaluate import run
rows=run(); print(f"{sum(ok for _,ok,_ in rows)}/{len(rows)} passed")
for q,ok,a in rows: print(ok,q,a)
