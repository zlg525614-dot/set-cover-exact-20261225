# exact set cover: iterative deepening, packing lower bound, memoised DFS
import os,sys
sys.setrecursionlimit(10000)
def solve_one(U,sets):
 full=(1<<U)-1
 sets=[s for s in dict.fromkeys(sets) if s]
 if not sets:return -1
 union=0
 for s in sets:union|=s
 if union!=full:return -1
 sets=[s for s in sets if not any(s!=t and s|t==t for t in sets)]
 # essential / greedy ub
 covered=0;ub=0
 while covered!=full:
  best=max(sets,key=lambda s:bin(s&~covered).count('1'));covered|=best;ub+=1
 elem_sets=[[] for _ in range(U)]
 for s in sets:
  m=s
  while m:
   b=m&-m;elem_sets[b.bit_length()-1].append(s);m-=b
 maxsize=max(bin(s).count('1') for s in sets)
 # packing elements: greedy maximal set pairwise not co-coverable -> lower bound (precompute conflicts)
 conflict=[0]*U
 for s in sets:
  elems=[i for i in range(U) if s>>i&1]
  for i in elems:
   for j in elems:conflict[i]|=1<<j
 def lower(uncovered):
  lb=(bin(uncovered).count('1')+maxsize-1)//maxsize
  # greedy packing
  u=uncovered;pack=0
  while u:
   b=u&-u;i=b.bit_length()-1;pack+=1;u&=~conflict[i]
  return max(lb,pack)
 from functools import lru_cache
 def can(uncovered,k,seen):
  if not uncovered:return True
  if k==0 or lower(uncovered)>k:return False
  if seen.get(uncovered,-1)>=k:return False
  # choose element fewest candidates
  cand=None;u=uncovered
  while u:
   b=u&-u;i=b.bit_length()-1;u-=b
   c=elem_sets[i]
   if cand is None or len(c)<len(cand):cand=c
   if len(c)<=2:break
  cand=sorted(cand,key=lambda s:-bin(s&uncovered).count('1'))
  for s in cand:
   if can(uncovered&~s,k-1,seen):return True
  seen[uncovered]=k
  return False
 for k in range(lower(full),ub+1):
  if can(full,k,{}):return k
 return ub
def main():
 inp=[x for x in os.listdir(os.environ.get('MAKEFUN_INPUT_DIR','/input')) if x.endswith('.in')][0]
 data=list(map(int,open(os.environ.get('MAKEFUN_INPUT_DIR','/input')+'/'+inp,'rb').read().split()))
 idx=0;T=data[0] if data else 0;idx=1;out=[]
 for _ in range(T):
  U=data[idx];M=data[idx+1];idx+=2;sets=[]
  for __ in range(M):
   k=data[idx];idx+=1;mask=0
   for ___ in range(k):mask|=1<<data[idx];idx+=1
   sets.append(mask)
  out.append(str(solve_one(U,sets)))
 os.makedirs(os.environ.get('MAKEFUN_OUTPUT_DIR','/output'),exist_ok=True)
 open(os.environ.get('MAKEFUN_OUTPUT_DIR','/output')+'/'+inp[:-3]+'.out','w').write('\n'.join(out)+'\n')
if __name__=='__main__':main()

// rev2
