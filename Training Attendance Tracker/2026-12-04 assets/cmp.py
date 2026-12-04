import json,csv,collections
pairs=json.load(open('pairs.json'))
def parse(f):
    blocks=[b.strip() for b in open(f,encoding='utf-8-sig').read().split('=====') if b.strip()]
    return [[l.split(' | ') for l in b.splitlines()] for b in blocks]
A,B=parse('res_A.txt'),parse('res_B.txt')
def num(x):
    try: return float(x)
    except: return None
rows=[]
# grand totals: first ceil(161/60)=3 blocks
tot={}
for side,R in (('A',A),('B',B)):
    for blk in R[:3]:
        h=[c.strip('[]') for c in blk[0]]
        for k,v in zip(h,blk[1]): tot.setdefault(int(k),{})[side]=v
per={}
for side,R in (('A',A),('B',B)):
    for blk in R[3:5]:
        h=[c.strip('[]') for c in blk[0]]
        for r in blk[1:]:
            for k,v in zip(h[1:],r[1:]): per.setdefault((int(k),r[0]),{})[side]=v
def st(a,b):
    na,nb=num(a),num(b)
    if a==b: return 'MATCH'
    if na is not None and nb is not None and abs(na-nb)<1e-9: return 'MATCH'
    return 'DIFF'
for j,(t,ma,mb) in enumerate(pairs):
    a,b=tot[j].get('A',''),tot[j].get('B','')
    rows.append(dict(level='All surveys',survey='',table=t,master_measure=ma,multilingual_measure=mb,master_value=a,multilingual_value=b,status=st(a,b)))
for (j,s),d in sorted(per.items()):
    t,ma,mb=pairs[j]; a,b=d.get('A',''),d.get('B','')
    rows.append(dict(level='Per survey',survey=s,table=t,master_measure=ma,multilingual_measure=mb,master_value=a,multilingual_value=b,status=st(a,b)))
c=collections.Counter((r['level'],r['status']) for r in rows); print(c)
for r in rows:
    if r['status']!='MATCH': print(r)
json.dump(rows,open('measure_rows.json','w'))
# records
rec=[]
for k,(blkA,blkB) in enumerate(zip(A[5:7],B[5:7])):
    t=['training_evaluation_eb','training_evaluation_IS'][k]
    ca=collections.Counter(); cb=collections.Counter()
    for r in blkA[1:]: ca[tuple(r[:3])]+=int(r[3])
    for r in blkB[1:]: cb[tuple(r[:3])]+=int(r[3])
    print(t,'keys A',len(ca),'rows',sum(ca.values()),'| keys B',len(cb),'rows',sum(cb.values()))
    for key in sorted(set(ca)|set(cb)):
        a,b=ca.get(key,0),cb.get(key,0)
        rec.append(dict(table=t,uid=key[0],num_training=key[1],survey_name=key[2],master_rows=a,multilingual_rows=b,
            status='VERIFIED' if a==b else 'MISSING IN MULTILINGUAL' if b==0 else 'MISSING IN MASTER' if a==0 else 'ROW COUNT DIFFERS'))
print(collections.Counter((r['table'],r['status']) for r in rec))
json.dump(rec,open('rec_rows.json','w'))
