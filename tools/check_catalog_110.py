#!/usr/bin/env python3
"""Проверка пользовательской матрицы CodEGE: 27 / 98 / 12 и наличие файлов."""
import json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
cat=json.loads((root/'data/catalog.json').read_text(encoding='utf-8'))
expected={1:(1,1),2:(4,0),3:(3,1),4:(1,1),5:(5,0),6:(5,1),7:(2,1),8:(6,0),9:(5,1),10:(1,1),11:(5,1),12:(3,0),13:(4,1),14:(4,0),15:(5,0),16:(4,0),17:(3,0),18:(3,1),19:(3,0),20:(3,0),21:(3,0),22:(4,1),23:(4,1),24:(4,0),25:(4,0),26:(5,0),27:(4,0)}
assert len(cat['tasks'])==27
seen=set();total=code=alg=0
for task in cat['tasks']:
    number=task['number']; c=a=0
    for item in task['templates']:
        assert item['id'] not in seen;seen.add(item['id']);total+=1
        folder=root/'data'/item['path'];config=json.loads((folder/'config.json').read_text(encoding='utf-8'))
        assert (config['id'],config['title'],config['task'])==(item['id'],item['title'],number)
        if item.get('mode')=='algorithm':
            a+=1;assert config.get('mode')=='algorithm' and len(config['steps'])>=3
        else:
            c+=1;assert (folder/'template.py').exists() and len(config['tests'])>=1
    assert (c,a)==expected[number],(number,c,a)
    code+=c;alg+=a
assert total==110 and code==98 and alg==12
print(f'OK: {len(expected)} номеров, {code} Python, {alg} алгоритмов, {total} карточек')
