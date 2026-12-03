import re, math
from collections import Counter
from llm import generate
DOCS={"leave":"Employees receive 20 days of annual leave.","security":"Report suspected security incidents to the help desk immediately.","access":"Managers approve access requests before IT provisions accounts."}
def vector(text): return Counter(re.findall(r"\w+",text.lower()))
def cosine(a,b): return sum(v*b[k] for k,v in a.items())/(math.sqrt(sum(v*v for v in a.values())*sum(v*v for v in b.values())) or 1)
def retrieve(question):
    ranked=sorted(((cosine(vector(question),vector(v)),k,v) for k,v in DOCS.items()),reverse=True)
    return [{"source":k,"text":v,"score":s} for s,k,v in ranked[:2] if s>0]
def run(question):
    hits=retrieve(question)
    if not hits: return {"answer":"Insufficient evidence","sources":[]}
    return {**generate(question,hits),"sources":hits}
