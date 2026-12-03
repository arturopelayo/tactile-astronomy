#!/usr/bin/env python3
"""V5 engineering competency checks; static graph only, no hardware/runtime."""
from pathlib import Path
import json,sys
from validate_graph import validate
P=Path(__file__).resolve().parents[1]/'model'
g=json.loads((P/'graph.json').read_text())
assert not validate(g)
n={x['id']:x for x in g['nodes']}; es={(e['subject'],e['predicate'],e['object']):e for e in g['edges']}
checks={
'chronological separation': ('PR-BLE-2016','precedes','PR-NFC-2017') in es,
'NFC emitter': ('SW-NFCTHREAD','emits','EV-NFC-CHANGE') in es,
'main subscription': ('SW-MAIN','subscribesTo','EV-NFC-CHANGE') in es,
'system channel no producer claimed': not any(e['predicate']=='emits' and e['object'].startswith('EV-SYS-') for e in g['edges']),
'API remains sketch': 'not an implemented server' in n['SW-API-SKETCH']['definition'],
'experiments observed not passed': all(e['status']=='observed_artifact' for e in g['edges'] if e['predicate']=='hasExperiment'),
'candidate replacements proposed': all(e['status']=='proposed' and n[e['object']]['status']=='proposed' for e in g['edges'] if e['predicate']=='candidateReplacement'),
'no duplicate edge IDs': len({e['id'] for e in g['edges']})==len(g['edges']),
}
for k,ok in checks.items(): print(k, 'PASS' if ok else 'FAIL')
assert all(checks.values())
# reject dependency with invalid range; historical evidence required.
x=json.loads(json.dumps(g));next(e for e in x['edges'] if e['predicate']=='dependsOn')['object']='TE';assert validate(x)
x=json.loads(json.dumps(g));next(e for e in x['edges'] if e['predicate']=='emits')['source_ids']=[];assert validate(x)
print('technical negative fixtures PASS')
