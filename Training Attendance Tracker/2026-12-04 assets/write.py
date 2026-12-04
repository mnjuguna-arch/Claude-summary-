import json,csv,sys,re
out=sys.argv[1]
ops=json.load(open('ops.json',encoding='utf-8')); act={o['name']:('Created in Multilingual' if o['op']=='create' else 'Updated in Multilingual to master logic') for o in ops}
rows=json.load(open('measure_rows.json'))
for r in rows: r['multilingual_action']=act.get(r['multilingual_measure'],'Unchanged (already identical)')
with open(out+'/Master vs Multilingual measure check 2026-12-04.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
rec=json.load(open('rec_rows.json'))
with open(out+'/Master vs Multilingual record check 2026-12-04.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.DictWriter(f,fieldnames=list(rec[0].keys())); w.writeheader(); w.writerows(rec)
w2=[dict(action='Created' if o['op']=='create' else 'Updated',table=o['table'],measure=o['name'],new_expression=o['expr'],previous_expression=o.get('old','')) for o in ops]
w2.append(dict(action='Not created (name clash)',table='',measure='Market Entry; Vision webs creation ability rating; BI Relevant Topic; Confidence in achieving goals rating',new_expression='Existing Multilingual measures Market_Entry / Vision webs creation ability ratings / BI relevant topic / Confidence in achieving goal rating carry the same logic',previous_expression=''))
w2.append(dict(action='SQL replaced',table='training_evaluation_eb; training_evaluation_IS',measure='',new_expression='Master NULL-preserving SQL (2026-12-01) + rename _ to space; IS gains [survey name], [CompletionDate]; eb [sales market training feedback comments] now Text',previous_expression='Old SQL (unanswered = 0)'))
with open(out+'/Multilingual DAX written 2026-12-04.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.DictWriter(f,fieldnames=list(w2[0].keys())); w.writeheader(); w.writerows(w2)
print(len(rows),len(rec),len(w2))
