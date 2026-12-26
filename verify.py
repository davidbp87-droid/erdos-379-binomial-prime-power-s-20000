
import csv,math
rows={int(r['n']):int(r['S']) for r in csv.DictReader(open('table.csv'))}
def S_kummer(n):
 # v_p(C(n,k)) = carries adding k and n-k in base p (Kummer), independent of solver sweep
 primes=[p for p in range(2,n+1) if all(p%q for q in range(2,int(p**.5)+1))]
 best=99
 for k in range(1,n):
  mx=0
  for p in primes:
   a,b,carry,c=k,n-k,0,0
   while a or b:
    if a%p+b%p+carry>=p:carry=1;c+=1
    else:carry=0
    a//=p;b//=p
   mx=max(mx,c)
  best=min(best,mx)
 return best
for n in range(2,301):
 assert S_kummer(n)==rows[n],(n,S_kummer(n),rows[n])
# exact binomial check small
for n in range(2,61):
 vals=[]
 for k in range(1,n):
  c=math.comb(n,k);mx=0;d=2;x=c
  while d*d<=x:
   e=0
   while x%d==0:x//=d;e+=1
   mx=max(mx,e);d+=1
  if x>1:mx=max(mx,1)
  vals.append(mx)
 assert min(vals)==rows[n],n
# tamper control
bad=dict(rows);bad[256]=99
assert any(S_kummer(n)!=bad[n] for n in [256])
print('verify379 OK: Kummer n<=300, exact comb n<=60, tamper rejected')
