#!/usr/bin/env python3
"""Validate qualified graph structure; no network or historical adjudication."""
import copy, json, sys
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker
from rdflib import Dataset, Graph
ROOT=Path(__file__).resolve().parents[1]
load=lambda p: json.loads(Path(p).read_text())
schema=load(ROOT/'model/graph-schema.json')
vocab=load(ROOT/'model/vocabulary.json')
def validate(g):
    errors=[e.message for e in Draft202012Validator(schema,format_checker=FormatChecker()).iter_errors(g)]
    nodes={n['id']:n for n in g['nodes']}
    if len(nodes)!=len(g['nodes']): errors.append('Duplicate node IDs')
    if len({e['id'] for e in g['edges']})!=len(g['edges']): errors.append('Duplicate edge IDs')
    for obj in g['nodes']+g['edges']:
        i=obj['id']
        if g['scope']=='public' and obj['visibility']!='public': errors.append(f'{i}: restricted in public graph')
        for src in obj['source_ids']:
            if src not in nodes or nodes[src]['type']!='EvidenceSource': errors.append(f'{i}: invalid evidence {src}')
            elif obj['visibility']=='public' and nodes[src]['visibility']!='public': errors.append(f'{i}: public refers to restricted evidence')
        if obj['status'] in vocab['historical_statuses'] and obj.get('type')!='EvidenceSource' and not obj['source_ids']: errors.append(f'{i}: historical assertion has no evidence')
    for e in g['edges']:
        i,s,p,o=(e[k] for k in ('id','subject','predicate','object'))
        if s not in nodes or o not in nodes: errors.append(f'{i}: dangling endpoint');continue
        r=vocab['relations'].get(p)
        if not r or nodes[s]['type'] not in r['domain'] or nodes[o]['type'] not in r['range']: errors.append(f'{i}: domain/range violation')
        if e['visibility']=='public' and any(nodes[k]['visibility']!='public' for k in (s,o)): errors.append(f'{i}: public edge to restricted node')
    return errors

def check(path):
    g=load(path); errs=validate(g)
    print(f"{g['scope']}: {len(g['nodes'])} nodes, {len(g['edges'])} edges; {len(errs)} errors")
    for e in errs: print(e)
    if errs: return False
    d=Dataset();d.parse(str(path.with_suffix('.jsonld')),format='json-ld');print(f'  RDF dataset: {len(d)} triples')
    nodes={n['id']:n for n in g['nodes']}; edges={(e['subject'],e['predicate'],e['object']) for e in g['edges']}
    qs=[('learning outcome',('L-MOON','addresses','LO-MOON') in edges),('scientific source',('REP-MOON','derivedFrom','SRC-LUNAR') in edges),('rights',('REP-MOON','hasRights','RIGHTS-MOON') in edges),('content binding',('PK-MOON','binds','OBJ-MOON') in edges),('no production claim',nodes['L-MOON']['status']=='proposed')]
    for q,ok in qs: print('  competency:',q,'PASS' if ok else 'FAIL')
    if not all(ok for _,ok in qs):return False
    mutations=[]
    x=copy.deepcopy(g);x['edges'][0]['object']='NONEXISTENT';mutations.append(('dangling edge',x))
    x=copy.deepcopy(g);x['edges'][0]['object']=x['edges'][0]['subject'];mutations.append(('domain/range',x))
    x=copy.deepcopy(g);x['edges'][0]['source_ids']=['NONEXISTENT'];mutations.append(('missing evidence',x))
    x=copy.deepcopy(g);x['edges'][0]['source_ids']=[];mutations.append(('uncited historical edge',x))
    if g['scope']=='public':
        x=copy.deepcopy(g);x['nodes'][0]['visibility']='restricted';mutations.append(('restricted node leak',x))
    for name,x in mutations:
        ok=bool(validate(x));print('  rejection test:',name,'PASS' if ok else 'FAIL')
        if not ok:return False
    return True
if __name__=='__main__':
    print(f"Vocabulary: {len(vocab['classes'])} classes, {len(vocab['relations'])} predicates, {len(vocab['statuses'])} statuses")
    t=Graph();t.parse(str(ROOT/'model/ontology.ttl'),format='turtle');print(f'Turtle vocabulary: {len(t)} triples')
    paths=[ROOT/'model/graph.json']+[Path(x) for x in sys.argv[1:]]
    sys.exit(0 if all(check(p) for p in paths) else 1)


