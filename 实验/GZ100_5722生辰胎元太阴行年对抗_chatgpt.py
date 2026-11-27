# GZ100 reproducible (pyswisseph/scipy); candidate transcription, not a verified primary text
import swisseph as s
from scipy.optimize import brentq
import json
def wrap(x): return (x+180)%360-180
def lon(j,p=s.SUN): return s.calc_ut(j,p,s.FLG_MOSEPH)[0][0]
def g(j):
 i=(int(j)+49)%60
 return '甲乙丙丁戊己庚辛壬癸'[i%10]+'子丑寅卯辰巳午未申酉戌亥'[i%12]
j=int(s.julday(1170,10,28,12,s.JUL_CAL))
assert j==2148701 and g(j)=='甲午'
r=brentq(lambda x:wrap(lon(x,s.MOON)-lon(x)),s.julday(1170,10,11,0,s.JUL_CAL),s.julday(1170,10,12,0,s.JUL_CAL))
fetus=[(d,s.revjul(j-d-.5,s.JUL_CAL),g(j-d),lon(j-d-.5)) for d in [300,275,270]]
jd=j-.5
p={name:lon(jd,k) for name,k in [('日',s.SUN),('月',s.MOON),('水',s.MERCURY),('金',s.VENUS),('火',s.MARS),('木',s.JUPITER),('土',s.SATURN),('计',s.MEAN_NODE),('孛',s.MEAN_APOG)]}
p['罗']=(p['计']+180)%360
target={'日':7,'月':2,'水':7,'金':7,'火':2,'木':2,'土':11,'罗':4,'计':10,'孛':0}
matches=sum(int(p[k]//30)==v for k,v in target.items())
bounds={k:[wrap(v*30-p[k]),wrap(v*30-p[k])+30] for k,v in target.items()}
n='角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸';n27=n.replace('牛','')
lodges=[n[(j+11)%28],n[(10+2*8+16)%28],n27[(n27.index('昴')+2)%27]]
annual=[[52,"双鱼"],[53,"白羊"],[54,"金牛"],[55,"双子"],[56,"巨蟹"],[57,"狮子"],[58,"双女"],[59,"天秤"],[60,"天蝎"],[61,"人马"],[62,"摩羯"],[63,"宝瓶"],[64,"双鱼"],[65,"白羊"],[66,"金牛"],[67,"双子"],[68,"巨蟹"],[69,"狮子"],[70,"双女"],[71,"天秤"],[72,"天蝎"],[73,"人马"],[74,"摩羯"],[75,"宝瓶"],[76,"双鱼"]]
signs='白羊 金牛 双子 巨蟹 狮子 双女 天秤 天蝎 人马 摩羯 宝瓶 双鱼'.split()
a_match=sum(signs[(8+a-1)%12]==z for a,z in annual)
assert matches==9 and lodges==['参','奎','觜'] and a_match==25
print(json.dumps(dict(j=j,conjunction_local=s.revjul(r+8/24,s.JUL_CAL),fetus=fetus,positions=p,matches=matches,bounds=bounds,lodges=lodges,annual=annual,annual_matches=a_match),ensure_ascii=False,indent=2))
