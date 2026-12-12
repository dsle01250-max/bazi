"""IR137: explicitly attested directional weights vs branch/stage tables.
Electronic readings, not facsimile collation; no prediction of actual lifespan.
"""
import json
from collections import Counter
# 肘後神樞下 L1276-1297, numeric weights and conventional compass groups.
sectors = [('北','子',81),('東北','丑寅',64),('東','卯',34),('東南','辰巳',41),('南','午',49),('西南','未申',29),('西','酉',26),('西北','戌亥',36)]
W={b:w for _,bs,w in sectors for b in bs}
assert len(W)==12 and sum(w for _,_,w in sectors)==360
# Separate witnesses. Expand explicit grouped branch tokens; no inference for unnumbered stages.
zong={'木': [('亥',26),('卯',34),('未',29),('酉',26),('戌',36),('子',81),('午',49)],
      '火': [('寅',64),('辰巳',41),('午',49),('戌',39),('子',36),('丑',64)],
      '金': [('巳',29),('未',29),('申',29),('酉',26),('丑',64),('卯',34),('辰',29)],
      '水': [('申',29),('戌',36),('亥',36),('子',81),('辰',41),('午',49),('未',29)]}
zong['土']=zong['水'].copy() # explicit same values in same text, not independent observations
# 肘後神樞 下 L1301-1323; 中 L1282-1303: metal 辰巳 has 40/41 electronic variant.
zhou={'水土':[('午',49),('子',81),('未申',29),('戌亥',36),('辰',20)],
      '火':[('子',81),('午',49),('丑寅',64),('辰巳',41),('戌',18)],
      '木':[('酉',26),('卯',34),('戌亥',36),('丑寅',64),('未',29)],
      '金':[('卯',34),('酉',26),('辰巳',41),('未申',29),('丑',32)]}
zhou_lower={k:list(v) for k,v in zhou.items()};zhou_lower['金'][2]=('辰巳',40)
# Distinct records; do not add duplicate readings of the same textual table as new samples.
def evaluate(data):
    rows=[{'root':e,'branch':b,'text':v,'direction':W[b]} for e,seq in data.items() for bs,v in seq for b in bs]
    return {'n':len(rows),'matches':sum(r['text']==r['direction'] for r in rows),'exceptions':[r for r in rows if r['text']!=r['direction']]}
# 肘後下 L1327-1346: retain only clear negative weights, not corrupt entries.
neg={'水土':[('酉',26),('丑寅',64),('卯',34),('巳',41)],'火':[('卯',34),('未申',29),('酉',26),('亥',36)],'木':[('子',81),('午',49)],'金':[('午',49),('戌亥',36),('子',81),('寅',64)]}
# Explicit four-column score example (肘後下 L1217-1229); and negative two-column example.
case_branches='巳申申巳'; case_weights=[W[b] for b in case_branches]; assert sum(case_weights)==140
neg_weights=[W[b] for b in '巳寅']; assert neg_weights==[41,64]
# Compare rule versions in 武家. Score is a textual arithmetic value, not an empirical outcome.
wujia=[W[b] for b in '丑丑寅寅']; assert sum(wujia)==256
assert evaluate(zong)['matches']==30 and evaluate(zong)['n']==35
assert evaluate(zhou)['matches']==25 and evaluate(zhou_lower)['matches']==23
# Three exceptional tomb weights equal floor(outer/2); wood tomb is a counterexample.
tombs=[(e,b,v) for e,b,v in [('水土','辰',20),('火','戌',18),('金','丑',32),('木','未',29)]]
tomb_test=[{'root':e,'branch':b,'text':v,'half_floor':W[b]//2,'full':W[b]} for e,b,v in tombs]
assert sum(r['text']==r['half_floor'] for r in tomb_test)==3
# A sum of 360 does not identify the generating map: 8! permutations also sum to 360.
assert len(set(w for _,_,w in sectors))==8
out={'sectors':sectors,'outer_sum':sum(w for _,_,w in sectors),'center_separate':100,'expanded_branch_sum':sum(W.values()),'zongjing':evaluate(zong),'zongjing_without_duplicate_earth':evaluate({k:v for k,v in zong.items() if k!='土'}),'zhouhou_41_variant':evaluate(zhou),'zhouhou_40_variant':evaluate(zhou_lower),'zhouhou_negative_clear':evaluate(neg),'named_example':{'branches':case_branches,'weights':case_weights,'sum':sum(case_weights),'zongjing_metal_prediction':29*4},'negative_example':{'branches':'巳寅','weights':neg_weights},'wujia':{'branches':'丑丑寅寅','weights':wujia,'sum':sum(wujia)},'tomb_half_diagnostic':tomb_test,'scope':'direction lookup and arithmetic only; stage gating, textual variants, center and origins unresolved'}
print(json.dumps(out,ensure_ascii=False,sort_keys=True,indent=2))
