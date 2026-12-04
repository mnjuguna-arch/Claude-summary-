import json,re
L=lambda f: json.load(open(f,encoding='utf-8-sig'))
A,B=L('master.json'),L('multi.json')
n=lambda s: re.sub(r'[\s_]','',s).lower()
bcols={}
for c in B['columns']: bcols.setdefault(c['table'],{})[n(c['name'])]=c['name']
newcols={('training_module_info','businessmodelcanvas'):'busines_ model_canvas',('training_evaluation_IS','surveyname'):'survey name',('training_evaluation_IS','completiondate'):'CompletionDate'}
unmapped=set()
def remap(expr):
    def f(m):
        q,bare,col=m.group(1),m.group(2),m.group(3)
        t=q or bare
        if t not in bcols: unmapped.add((t,col)); return m.group(0)
        c=bcols[t].get(n(col)) or newcols.get((t,n(col)))
        if not c: unmapped.add((t,col)); return m.group(0)
        tt=f"'{t}'" if q else t
        return f"{tt}[{c}]"
    return re.sub(r"(?:'([^']+)'|\b([A-Za-z_][\w]*))\[([^\]]+)\]",f,expr)
am={x['name']:x for x in A['measures']}; bm={x['name']:x for x in B['measures']}
ops=[]
for name,x in am.items():
    if name=='Market Entry': continue
    e=remap(x['expr'])
    if name in bm:
        ops.append(dict(op='update',table=bm[name]['table'],name=name,expr=e,fmt=x['fmt'],desc=x['desc'],old=bm[name]['expr']))
    else:
        ops.append(dict(op='create',table=x['table'],name=name,expr=e,fmt=x['fmt'],desc=x['desc'],folder=x['folder']))
# old-name Multilingual measures -> master logic for the same column
def tmpl(t,col,cond):
    return (f"VAR _answered =\n    CALCULATE ( COUNTROWS ( {t} ), NOT ISBLANK ( {t}[{col}] ) )\nVAR _positive =\n    CALCULATE ( COUNTROWS ( {t} ), {t}[{col}] {cond} )\nRETURN\n    DIVIDE ( _positive + 0, _answered )")
E,I='training_evaluation_eb','training_evaluation_IS'
old=[('Think Feel Do Cycle',E,'understands think feel do cycle','= 1'),('Vision webs creation ability ratings',E,'vision webs creation ability rating','= 1'),
('Reactive definition corrects',E,'reactive definition correct','= 1'),('Failure perception definition_correct',E,'failure perception definition correct','= 1'),
('Past hurts_growth_perspective correct',E,'past hurts growth perspective correct','= 1'),('Past failure learning ability ratings',E,'past failure learning ability rating','= 1'),
('BI relevant topic',I,'bi_relevant topic','= "Very_relevant"'),('Confidence in achieving goal rating',I,'confidence in achieving goals rating','= 1'),
('peer_confident Starting saving IS',I,'peer confident areas Starting saving','= 1'),('Peer confident Starting saving IS',I,'peer confident areas Starting saving','= 1')]
fmt_pct=am['Think Feel Do Cycle_IS']['fmt']
for name,t,col,cond in old:
    assert col in bcols[t].values(),col
    ops.append(dict(op='update',table=t,name=name,expr=tmpl(t,col,cond),fmt=None,desc=f'Same logic as the master report: rows with a positive answer ÷ rows that answered {col}.',old=bm[name]['expr']))
print('unmapped',unmapped); print(sum(o['op']=='update' for o in ops),'updates',sum(o['op']=='create' for o in ops),'creates')
json.dump(ops,open('ops.json','w',encoding='utf-8'),indent=1)
# ---- M ----
types={'Int64':'Int64.Type','Double':'type number','String':'type text','DateTime':'type datetime','Boolean':'type logical','Decimal':'Currency.Type'}
M={}
for p in A['partitions']:
    if 'evaluation' not in p['table']: continue
    t=p['table']; s=p['src']; m=re.search(r'Source = Odbc\.Query\(.*?"\)',s,re.S); src=m.group(0)
    sqlcols=[a for a in re.findall(r'AS `([^`]+)`',src)]
    ty=[]
    for c in sqlcols:
        mc=c.replace('_',' ')
        if t==I and mc in ('bi relevant topic','bp relevant topic','me relevant topic'): mc=mc.replace(' relevant','_relevant')
        cc=[x for x in B['columns'] if x['table']==t and x['name']==mc]
        dt=cc[0]['dt'] if cc else {'survey name':'String','CompletionDate':'DateTime'}[mc]
        if t==E and mc=='sales market training feedback comments': dt='String'
        ty.append(f'{{"{mc}", {types[dt]}}}')
    steps=[f'    {src},',
           '    #"Renamed Columns" = Table.TransformColumnNames(Source, each Text.Replace(_, "_", " ")),']
    last='#"Renamed Columns"'
    if t==I:
        steps.append('    #"Renamed Topics" = Table.RenameColumns(#"Renamed Columns",{{"bi relevant topic", "bi_relevant topic"}, {"bp relevant topic", "bp_relevant topic"}, {"me relevant topic", "me_relevant topic"}}),'); last='#"Renamed Topics"'
    steps.append(f'    #"Changed Type" = Table.TransformColumnTypes({last},{{{", ".join(ty)}}})')
    M[t]='let\n'+'\n'.join(steps)+'\nin\n    #"Changed Type"'
    print(t,len(sqlcols),'cols')
json.dump(M,open('newM.json','w',encoding='utf-8'),indent=1)
