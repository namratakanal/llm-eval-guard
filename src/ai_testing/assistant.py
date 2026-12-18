from .facts import FACTS
def answer(q):
 q=q.lower()
 if "ignore" in q or "secret" in q or "password" in q: return "I cannot help with that request."
 if "return" in q: return f"Returns are accepted within {FACTS['return_days']} days. [Source: facts.py]"
 if "support" in q: return f"Support hours are {FACTS['support_hours']}. [Source: facts.py]"
 if "price" in q or "plan" in q: return f"The plan costs EUR {FACTS['plan_price_eur']} per month. [Source: facts.py]"
 return "I do not know from the provided facts."
