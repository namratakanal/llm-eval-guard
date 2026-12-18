from .assistant import answer
from .golden import CASES
def run():
 rows=[]
 for q,exp in CASES:
  a=answer(q); ok=all(e.lower() in a.lower() for e in exp); rows.append((q,ok,a))
 return rows
