# GZ560. Actual executed Python transcription and modular checks; standalone consolidation.
from collections import Counter
st="甲乙丙丁戊己庚辛壬癸";br="子丑寅卯辰巳午未申酉戌亥"
# Wikisource 五行精紀 釋日時貴格 L3157-3279. Raw hour fields, including anomalies.
rows="""甲子 丙寅己巳辛未乙亥
甲寅 甲子乙丑丙寅戊辰己巳辛未
甲辰 乙丑丙寅庚午甲戌
甲午 甲子辛未壬申癸酉
甲申 乙丑丙寅己巳辛未壬申乙亥
甲戌 甲子丙寅辛卯乙亥
乙丑 戊寅己卯辛未甲申乙酉丁亥
乙卯 丙子己卯壬午甲申
乙巳 丙子壬午甲申丙戌丁亥
乙未 丙子己卯丁亥
乙酉 丙子己卯丁亥庚辰
乙亥 丙子庚辰甲申
丙子 壬辰癸巳甲申
丙寅 己丑乙亥庚寅辛卯癸巳
丙辰 庚寅甲午己亥
丙午 壬辰癸巳丙申戊戌己亥
丙申 戊子己丑癸巳
丙戌 己丑辛卯癸巳甲午丙申
丁丑 壬寅丙午戊申
丁卯 壬寅甲辰丙午辛亥
丁巳 庚子辛丑壬寅丙午丁未
丁未 壬寅丙午庚戌
丁酉 壬寅甲辰丙午辛亥
丁亥 壬寅甲辰丙午
戊子 甲寅乙卯丁巳戊午
戊寅 甲寅丁巳癸亥
戊辰 丁巳庚申癸亥乙卯
戊午 甲寅丁巳癸亥
戊申 壬子丁巳己未
戊戌 乙卯丁巳己未
己丑 甲子庚午壬申甲戌丙寅
己卯 丙寅庚午甲戌乙亥
己巳 甲子庚午甲戌乙亥
己未 甲子庚午丙寅
己酉 丙寅庚午辛未壬申
己亥 丙寅庚午壬申乙亥
庚子 丙子甲申丁亥
庚寅 丁丑癸未甲申戊寅辛巳丁亥
庚辰 辛巳壬午甲申乙酉
庚午 丙子癸未甲申丁亥
庚申 丁丑甲申乙酉
庚戌 丙子戊寅壬午癸未甲申
辛丑 戊子己丑庚寅癸巳丙申丁酉己亥
辛卯 庚寅戊子丙申
辛巳 庚寅戊子癸巳甲午丙申丁酉
辛未 戊子庚寅壬辰丁酉丙申己亥
辛酉 戊子庚寅壬辰癸巳丙申丁酉
辛亥 戊子庚寅壬辰丁酉
壬子 辛丑壬寅丙午辛亥
壬寅 庚子壬寅丁未辛亥
壬辰 壬寅甲辰己酉辛亥
壬午 壬寅癸卯甲辰丁未辛亥
壬申 庚子壬寅甲辰乙巳辛亥
壬戌 壬寅庚戌辛亥
癸丑 甲寅丙寅戊午庚申癸亥
癸卯 癸丑乙卯辛丑癸辛
癸巳 壬子甲寅庚申
癸未 甲寅丙辰癸亥
癸酉 丙辰庚申癸亥
癸亥 壬子甲寅戊午庚申癸亥"""
pairs=[(d,a[i:i+2]) for d,a in map(str.split,rows.splitlines()) for i in range(0,len(a),2)]
valid=[(d,h) for d,h in pairs if h[0] in st and h[1] in br]
bad=[(d,h,st[(2*st.index(d[0])+br.index(h[1]))%10]+h[1]) for d,h in valid if st.index(h[0])!=(2*st.index(d[0])+br.index(h[1]))%10]
print(len(rows.splitlines()),len(pairs),len(valid),len(bad),bad,[(d,h) for d,h in pairs if (d,h) not in valid])
print(Counter((st.index(h[0])-br.index(h[1])-2*st.index(d[0]))%10 for d,h in valid))
print("fixed offset best",max(sum((st.index(h[0])-br.index(h[1]))%10==i for d,h in valid) for i in range(10)))
for group in [valid,[(d,h) for d,h in valid if st.index(d[0])<5]]:
 scores=[(sum((a*st.index(d[0])+br.index(h[1])+b)%10==st.index(h[0]) for d,h in group),a,b) for a in range(10) for b in range(10)]
 print(len(group), sorted(scores,reverse=True)[:5])
# Jingyou textual examples; each grouped day pair expanded, not independent witnesses.
j=[(d,h) for ds,h in [("甲己","甲子"),("丙辛","甲午"),("戊癸","甲寅"),("乙庚","甲申"),("丁壬","甲辰"),("甲己","甲戌"),("乙庚","丁亥"),("丙辛","壬辰"),("丁壬","丙午"),("丙辛","己亥"),("甲","戊辰")] for d in ds]
print(len(j),sum((2*st.index(d)+br.index(h[1]))%10==st.index(h[0]) for d,h in j))
# Secondary calendrical constraint from 五不遇時, only modular relation.
p=[(d,h) for d,h in zip(st,"午巳辰卯寅丑子酉申未")]
print([(d,st[(2*st.index(d)+br.index(h))%10]+h) for d,h in p])
print(sum((2*st.index(d)+br.index(h))%10==(st.index(d)+6)%10 for d,h in p))
# No chronology deduced from arithmetic; no original manuscript page inspected.
