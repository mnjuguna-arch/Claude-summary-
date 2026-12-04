import json,re
L=lambda f: json.load(open(f,encoding='utf-8-sig'))
A,B=L('master.json'),L('multi.json')
bm={x['name'] for x in B['measures']}|{o['name'] for o in json.load(open('ops.json',encoding='utf-8')) if o['op']=='create'}
alias={'Market Entry':'Market_Entry','Vision webs creation ability rating':'Vision webs creation ability ratings','BI Relevant Topic':'BI relevant topic','Confidence in achieving goals rating':'Confidence in achieving goal rating'}
pairs=[]
for x in A['measures']:
    y=alias.get(x['name'],x['name'])
    if y in bm: pairs.append((x['table'],x['name'],y))
# old-name Multilingual measures vs master measure on same column
col2m={}
for x in A['measures']:
    m=re.search(r"NOT ISBLANK \( (\w+)\[(\w+)\] \)",x['expr'])
    if m: col2m.setdefault((m.group(1),m.group(2)),x['name'])
E,I='training_evaluation_eb','training_evaluation_IS'
old=[('Think Feel Do Cycle',E,'understands_think_feel_do_cycle'),('Reactive definition corrects',E,'reactive_definition_correct'),('Failure perception definition_correct',E,'failure_perception_definition_correct'),
('Past hurts_growth_perspective correct',E,'past_hurts_growth_perspective_correct'),('Past failure learning ability ratings',E,'past_failure_learning_ability_rating'),
('peer_confident Starting saving IS',I,'peer_confident_areas_Starting_saving'),('Peer confident Starting saving IS',I,'peer_confident_areas_Starting_saving')]
for y,t,c in old: pairs.append((t,col2m[(t,c)],y))
json.dump(pairs,open('pairs.json','w'),indent=0)
q=lambda s: s.replace(']',']]')
def dax(side):
    out=[]
    names=[p[1] if side=='A' else p[2] for p in pairs]
    for i in range(0,len(names),60):
        out.append('EVALUATE ROW('+', '.join(f'"{j}", [{q(nm)}]' for j,nm in enumerate(names[i:i+60],i))+')\n-----')
    for t in (E,I):
        sv='survey_name' if side=='A' else 'survey name'
        idx=[(j,p[1] if side=='A' else p[2]) for j,p in enumerate(pairs) if p[0]==t]
        out.append(f'EVALUATE SUMMARIZECOLUMNS({t}[{sv}], '+', '.join(f'"{j}", [{q(nm)}]' for j,nm in idx)+')\n-----')
    for t in (E,I):
        u,nt,sv=('uid','num_training','survey_name') if side=='A' else ('uid','num training','survey name')
        out.append(f'EVALUATE SUMMARIZECOLUMNS({t}[{u}], {t}[{nt}], {t}[{sv}], "n", COUNTROWS({t}))\n-----')
    open(f'ver_{side}.dax','w',encoding='utf-8').write('\n'.join(out))
dax('A');dax('B');print(len(pairs),'pairs')
