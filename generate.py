
import csv,json,collections
rows=list(csv.DictReader(open('table.csv')))
for r in rows:
 for k in r:r[k]=int(r[k])
dist=collections.Counter(r['S'] for r in rows)
rec=[];best=-1
for r in rows:
 if r['S']>best:best=r['S'];rec.append([r['n'],r['S']])
res=dict(N=rows[-1]['n'],distribution=dict(sorted(dist.items())),records=rec,
 max_S=best,first_max=[r['n'] for r in rows if r['S']==best][:20],
 count_max=sum(1 for r in rows if r['S']==best),
 first_S_ge_4=min((r['n'] for r in rows if r['S']>=4),default=None))
json.dump(res,open('results.json','w'),indent=1);print(res)
