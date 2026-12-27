"""Check published summary statistics from aggregate counts. Standard library only."""
from pathlib import Path
import csv
from collections import defaultdict
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]
def read(name):
    with (ROOT / 'data' / (name + '.csv')).open(encoding='utf8', newline='') as f:
        return list(csv.DictReader(f))

def groups(records, *keys):
    result = defaultdict(list)
    for row in records:
        result[tuple(row[k] for k in keys)].append(row)
    for group in result.values():
        assert len(group) == 5 and len({x['seed'] for x in group}) == 5
    return result

def check(value, target, places=6):
    if abs(float(value) - float(target)) > 0.50001 * 10**(-places):
        raise ValueError(f'{value} vs {target} at {places} decimals')

def pct(records, field):
    return 100 * mean(int(r[field]) / int(r['n']) for r in records)

def verify():
    if not __debug__:
        raise SystemExit("Run without -O to enable all checks.")
    pools = read('table4_pools')
    assert sum(int(v['distinct_segments']) for v in pools) == 581518
    assert sum(int(v['pools']) for v in pools) == 64
    main = read('main_by_seed')
    assert len(main) == 1350
    assert len({(v['generator'],v['seed'],v['k']) for v in main}) == 180
    for v in main:
        assert 0 <= int(v['top1_hits']) <= int(v['top2_hits']) <= int(v['n']) == 600
        v['model'] = v['model'].split('[')[0]
    models = groups(main, 'generator','k','model')
    for i in (1, 2):
        heat = read(f'fig3{"ab"[i-1]}_top{i}_percent')
        assert len(heat) == 9 and all(len(v)==10 for v in heat)
        for row in heat:
            m = row['Generator']
            for model,value in list(row.items())[1:]:
                check(pct(models[m,'20',model],f'top{i}_hits'),value)
    extra = groups(read('table7_extra_by_seed'),'generator','setting')
    for v in read('table7_identification'):
        m = v['Generator']
        for i in (1,2):
            col = f'top{i}_hits'
            check(pct(models[m,'20','Feature-BEST'],col),v[f'FB{i}'],2)
            for setting in ('SKP','STP'):
                target = v[setting+str(i)]
                if m in ('PTH-hex','Tweak'):
                    assert target == 'N/A'
                else:
                    check(pct(extra[m,setting],col),target,2)
    budget = groups(read('budget_by_seed'),'generator','beta')
    for v in read('table8_false_alarms'):
        for b in ('1','10','100','1000'):
            g = budget[v['Generator'],b]
            check(pct(g,'fixed_hits'),v['dos'+b],2)
            check(pct(g,'informed_hits'),v['fpp'+b],2)
    curves = groups(read('threshold_by_seed'),'generator','alpha')
    assert len(curves) == len(read('fig4_threshold_percent')) == 90
    for v in read('fig4_threshold_percent'):
        g = curves[v['Generator'],v['alpha']]
        check(pct(g,'fpp_hits'),v['FPP_pct'])
        first, second = pct(g,'fb_hits'), pct(g,'supp_hits')
        check(first,v['FNP_FB_pct'])
        check(second,v['FNP_supp_pct'])
        check(max(first,second),v['FNP_max_pct'])
        assert all(r['supplement']==v['Supplementary_ranker'] for r in g)
    val = groups(read('validation_by_seed'),'beta','alpha')
    table = {v['alpha']: v for v in read('table9_validation')}
    for r in read('validation_summary'):
        g = val[r['beta'],r['alpha']]
        assert sum(int(x['n']) for x in g) == int(r['n']) == 100000
        for k in ('FPP','FNP'):
            assert sum(int(x[k+'_hits']) for x in g) == int(r[k+'_hits'])
            check(pct(g,k+'_hits')/100, r[k], 10)
        if r['beta']=='1000':
            v = table[r['alpha']]
            assert v['False alarms']==r['FPP_hits']
            for field, key, places in [('FPP','FPP',4),('FNP','FNP',3),('CI_low','FPP_ci95_low',4),('CI_high','FPP_ci95_high',4),('Ideal_FNP','theoretical_FNP',1)]:
                check(100*float(r[key]),v[field],places)
    check(100*float(read('validation_plans')[0]['top_beta_mass']),0.829,3)
    costs = {r['scheme']:r for r in read('fig5b_comparison')}
    check(100*(1-float(costs['Issued-PTH-Cap']['mean_us'])/float(costs['Issued-PTH']['mean_us'])),44.12,2)
    for r in costs.values():
        assert sum(int(r[c]) for c in ('salt_bytes','hash_bytes','checker_bytes')) == int(r['total_bytes']) == 962
    assert [int(r['k']) for r in read('fig5a_scaling')]==[4,10,20,50]
    print('PASS: 180 conditions, 162 heatmap cells, 90 threshold points, Tables 4 and 7-9, validation and cost checks.')

if __name__ == '__main__':
    verify()
