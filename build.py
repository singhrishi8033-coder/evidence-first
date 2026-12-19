from pathlib import Path
import json
root=Path(__file__).resolve().parent
data=json.loads((root/'cases.json').read_text(encoding='utf-8'))
template=(root/'demo.template').read_text(encoding='utf-8')
assert template.count('__CASES__')==1
(root/'Evidence-First.html').write_text(template.replace('__CASES__',json.dumps(data)),encoding='utf-8')
