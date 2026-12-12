import json
E = '木火土金水'

def relation(actor, target):
    d = (E.index(target)-E.index(actor)) % 5
    return ['同','生','克','被克','被生'][d]

# Xingxue dacheng vol.8, lines 145,149,151. Rule examples, not independent charts.
cases = [('水','土','火','克'),('土','水','金','生'),('土','木','金','生'),('火','木','土','生'),('火','金','土','生')]
rows = [dict(actor=a, target=t, root=r, text=y, literal=relation(a,t), root_relative=relation(a,r)) for a,t,r,y in cases]
scores = {k:sum(x[k]==x['text'] for x in rows) for k in ('literal','root_relative')}
assert scores == {'literal':0, 'root_relative':5}
# Five elements compendium vol.29, Registrar Jiang. Nayin labels from the passage.
stems = dict(zip('甲乙丙丁戊己庚辛壬癸','木木火火土土金金水水'))
pillars = ['癸亥','辛酉','丁丑','壬寅']; nayin = list('水木水金')
roles = dict(zip(['年','月','日','时'],pillars))
def wife_element(e): return E[(E.index(e)+2)%5]
models = {}
for name,values,center in [('day_nayin',nayin,2),('year_nayin',nayin,0),('day_stem',[stems[p[0]] for p in pillars],2)]:
    target=wife_element(values[center]); models[name]={'center':values[center],'target':target,'matches':[p for p,v in zip(pillars,values) if v==target]}
assert models['day_nayin']==models['year_nayin']
assert models['day_nayin']['matches']==[] and models['day_stem']['matches']==['辛酉']
# Variant in related texts: not two independent events.
R=dict(zip('子丑寅卯辰巳午未申酉戌亥',['土','土','木','火','金','水','日','月','水','金','火','木']))
variants={p:R[p[-1]] for p in ('丁亥','丁卯')}
assert variants=={'丁亥':'木','丁卯':'火'}
# P4071: apply the LATER rule only as an experiment, then query the transcribed historical positions.
# Day text 己巳, hour branch 申; hour stem is not needed.
positions={'木':'宝瓶','火':'双女','水':'双女'}
p4071=[{'role':k,'branch':b,'selected':R[b],'recorded_position':positions[R[b]]} for k,b in [('年','寅'),('月','戌'),('日','巳'),('时','申')]]
print(json.dumps({'root_relative_cases':rows,'scores':scores,'jiang_pillars':roles,'jiang_models':models,'variants':variants,'P4071_later_rule_conditional':p4071},ensure_ascii=False,sort_keys=True))
