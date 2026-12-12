import json
# Xingxue dacheng vol.1 palace rulers, seven distinct luminaries.
R=dict(zip('子丑寅卯辰巳午未申酉戌亥',['土','土','木','火','金','水','日','月','水','金','火','木']))
E=dict(zip('子丑寅卯辰巳午未申酉戌亥','水土木木土火火土金金土水'))
# Vol.4 two separate illustrative passages, not a named birth record.
A=[('月','丙寅','木'),('日','乙巳','水'),('时','丙戌','火')]
# Gujin tushu jicheng arts 590, page113; rule example, not blind historical sample.
B=[('年','庚申','水'),('月','戊寅','木'),('日','丁卯','火'),('时','丙午','日'),('胎元','己巳','水')]
def compare(rows):
    return [{'role':k,'pillar':p,'text':v,'palace':R[p[-1]],'branch_element':E[p[-1]]} for k,p,v in rows]
def scores(rows):
    return {name:sum(row[name]==row['text'] for row in rows) for name in ('palace','branch_element')}
a,b=compare(A),compare(B)
assert scores(a)=={'palace':3,'branch_element':1}
assert scores(b)=={'palace':5,'branch_element':1}
# Vol.12: fixed address, conditional primary use, not a horoscope or day-count.
well=[{'season':s,'light':d,'palace':'月','nominal_lodge':'木','effective':'木' if s=='春' and d=='昼' else '月'} for s in '春夏秋冬' for d in ('昼','夜')]
assert sum(x['effective']=='木' for x in well)==1
# Vol.4 L50/52 example versus Sanming vol.7 male day-stem-relative rule, conditional juxtaposition only.
rel={'day_stem':'乙','spouse':{'stellar_branch':'水','stem_element':'土'},'child':{'stellar_branch':'火','stem_element':'金'}}
print(json.dumps({'vol4':a,'vol4_scores':scores(a),'qintang':b,'qintang_scores':scores(b),'well':well,'relative_role_counterexample':rel},ensure_ascii=False,sort_keys=True))
