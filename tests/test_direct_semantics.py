"""Run the recorded native/source corpus against an ordinarily installed wheel."""
from pathlib import Path
import json
reference=json.loads((Path(__file__).resolve().parents[1]/'translation/direct-reference.json').read_text())
import pcc_node_runtime as package
actual=[getattr(package,case['method'])(*case['args']) for case in reference['cases']]
assert actual==reference['expected'], [(i,a,e) for i,(a,e) in enumerate(zip(actual,reference['expected'])) if a!=e]
print(reference['package'],reference['calls'],'direct semantics comparisons passed')
