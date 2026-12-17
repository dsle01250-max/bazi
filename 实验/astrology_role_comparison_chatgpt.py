"""全球占星技术语义结构 01 | 表内核查。无第三方依赖，不起新盘。
用法  python 实验/astrology_role_comparison_chatgpt.py [--export PATH]
原始规则、文本层级和适用范围见《从四柱看谁当令谁作主》。交叉解释均为研究者试读。
"""
import argparse
import csv
from io import StringIO
from pathlib import Path
from collections import Counter

GAN = '甲乙丙丁戊己庚辛壬癸'
ZHI = '子丑寅卯辰巳午未申酉戌亥'
WX = '木火土金水'
ELEM = dict(zip(GAN, '木木火火土土金金水水'))
# 《渊海子平》〈又地支藏遁歌〉，仅取成员，不解读排列先后。
CANG = dict(zip(ZHI, '癸 癸辛己 甲丙戊 乙 乙戊癸 庚丙戊 丁己 乙己丁 庚壬戊 辛 辛丁戊 壬甲'.split()))
# 《三命通会》卷二〈论人元司事〉。艮土、坤土原记；未、丑末段统一写土，避巳己字形歧义。
ORDER = dict(zip(ZHI, [
    [('壬',7),('癸',23)], [('癸',7),('庚',5),('土',18)],
    [('艮土',5),('丙',5),('甲',20)], [('甲',7),('乙',23)],
    [('乙',7),('壬',5),('戊',18)], [('戊',7),('庚',5),('丙',18)],
    [('丙',7),('丁',23)], [('丁',7),('甲',5),('土',18)],
    [('坤土',5),('壬',5),('庚',20)], [('庚',7),('辛',23)],
    [('辛',7),('丙',5),('戊',18)], [('戊',5),('甲',5),('壬',20)]]))
# 《三命通会》卷三、卷六。巳午寄禄。下列只表示归禄关系，不生成命局。
LU = dict(zip(GAN, '寅卯巳午巳午申酉亥子'))
# 《古今图书集成》艺术典卷567〈宫分所属〉。只借宫名固定标签，不能当作生月。
SIGNS = '白羊 金牛 双子 巨蟹 狮子 室女 天秤 天蝎 人马 摩羯 宝瓶 双鱼'.split()
BRANCH = '戌酉申未午巳辰卯寅丑子亥'
DOM = '火金水月日水金火木土土木'
# Ptolemy, Tetrabiblos I.20, Egyptian terms (Robbins). 不是等宽，非迦勒底表。
BOUNDS = [
    ('木金水火土',[6,6,8,5,5]), ('金水木土火',[8,6,8,5,3]),
    ('水木金火土',[6,6,5,7,6]), ('火金水木土',[7,6,6,7,4]),
    ('木金土水火',[6,5,7,6,6]), ('水金木火土',[7,10,4,7,2]),
    ('土水木金火',[6,8,7,7,2]), ('火金水木土',[7,4,8,5,6]),
    ('木金水土火',[12,5,4,5,4]), ('水木金土火',[7,7,8,4,4]),
    ('水金木火土',[7,6,7,5,5]), ('金木水火土',[12,4,3,9,2])]
# 《三命通会》卷一纳音配对，甲子乙丑起。另以项目 A3 的49数法校验。
NAYIN = '金火木土金火水土金木' '水土火木水金火木土金' '火水土金木水土火木水'
CYCLE = tuple(GAN[i%10]+ZHI[i%12] for i in range(60))
# Greenbaum & Jones, P.Berl. 9825, vi, viii–xvii, xviii。
# 只选用有明文的五个位置作判别，不将它们视为等权或独立样本。
WITNESS = [
    ('上升','室女',10,57,'水金'), ('水星','人马',13,53,'木金'),
    ('生前最近一次望','金牛',20,30,'金木'), ('胜利点','金牛',19,36,'金木'),
    ('福点','摩羯',9,35,'土木')]
RECORDED = '木金'  # 纸草末行，先主后分有，仅比较标识，不等同于两个特定技术职称。

def nayin49(i):
    even = i - i%2
    value = 49 - sum(9-k%5 + 9-k%6 for k in (even,even+1))
    return '金木土火水'[value%5]

def duty(z, day):
    """序号从1起，只在条文本身的30日模式内使用。"""
    if not 1 <= day <= 30:
        raise ValueError(day)
    for g,n in ORDER[z]:
        if day <= n:
            return g
        day -= n
    raise ValueError(z)

def edges(i):
    names,widths = BOUNDS[i]
    lo = 0
    for planet,width in zip(names,widths,strict=True):
        yield lo, lo+width, planet
        lo += width

def read_pair(sign, d, m):
    """示例均在界内。程序用左闭右开，对恰好压界的古代记法不作裁决。"""
    i = SIGNS.index(sign)
    if not (0 <= d < 30 and 0 <= m < 60):
        raise ValueError((d,m))
    bound = next(p for a,b,p in edges(i) if 60*a <= 60*d+m < 60*b)
    return DOM[i]+bound

def table():
    by_gan = {(p[1],ELEM[p[0]]):p for p in CYCLE}
    by_na = {(p[1],NAYIN[i//2]):p for i,p in enumerate(CYCLE)}
    assert len(by_gan)==len(by_na)==60
    rows=[]
    for i,sign in enumerate(SIGNS):
        z=BRANCH[i]
        for k,(lo,hi,v) in enumerate(edges(i),1):
            x,y = by_gan[z,v],by_na[z,v]
            rows.append((sign,z,k,lo,hi,v+'星',x,y,'同' if x==y else '异',CANG[z]))
    return rows

def exchange(x,y):
    return LU[x[0]]==y[1] and LU[y[0]]==x[1]

def opposite(x,y):
    return (ZHI.index(x[1])-ZHI.index(y[1]))%12==6

def group(xs):
    return {frozenset(s) for s in xs}

def check(rows):
    if not __debug__:
        raise RuntimeError('须启用 Python 断言')
    assert len(set(CYCLE))==60 and len(NAYIN)==30
    assert all(nayin49(i)==NAYIN[i//2] for i in range(60))
    assert set(BRANCH)==set(ZHI) and len(BRANCH)==len(SIGNS)==12
    assert all(len(p)==5 and set(p)==set(WX) and min(w)>0 and sum(w)==30 for p,w in BOUNDS)
    assert len(rows)==60 and set(r[6] for r in rows)==set(r[7] for r in rows)==set(CYCLE)
    assert [(r[6],r[7]) for r in rows if r[1]=='寅' and r[5]=='金星']==[('庚寅','壬寅')]
    assert all(sum(n for _,n in ls)==30 for ls in ORDER.values())
    extra = {z:''.join(g for g,n in ORDER[z] if g in GAN and g not in CANG[z]) for z in ZHI}
    assert Counter(r[8] for r in rows)=={'同':16,'异':44}
    # 方向固定：从司事表中找出藏干歌未列的明写干，再看是否有同五行的另一干。
    assert {k:v for k,v in extra.items() if v}==dict(zip('子卯午酉辰未戌丑亥','壬甲丙庚壬甲丙庚戊'))
    for z in '子卯午酉辰未戌丑':
        g=extra[z]
        idx=GAN.index(g)
        assert idx%2==0 and GAN[idx+1] in CANG[z]
        assert ORDER[z][0 if z in '子卯午酉' else 1]==(g,7 if z in '子卯午酉' else 5)
    hidden = {(z,ELEM[g]) for z in ZHI for g in CANG[z]}
    season = {(z,ELEM.get(g,g[-1])) for z in ZHI for g,n in ORDER[z]}
    assert len(hidden)==len(season)==28 and len(hidden & season)==27
    assert hidden-season=={('午','土')} and season-hidden=={('亥','土')}
    print('按支及五行取集合，两表各28，共27；藏干独有午土，司事独有亥土')
    # 《滴天髓阐微》月令两例，查柱是否合法、月干时干是否吻合。未据此反推历年。
    cases=['甲戌 丙寅 戊寅 丙辰','甲戌 丙寅 戊辰 庚申']
    for rec in cases:
        y,m,d,h=rec.split()
        assert all(x in CYCLE for x in (y,m,d,h))
        assert GAN[(GAN.index(y[0])*2+2)%10]==m[0] and m[1]=='寅'
        assert GAN[(GAN.index(d[0])*2+ZHI.index(h[1]))%10]==h[0]
        assert set(CANG[m[1]]) <= {s[0] for s in (y,m,d,h)}
    # 第二例原记戊司令。下面只是把第六日代入另一书的首表，特意保留差别。
    assert duty('寅',6)!='戊' and duty('寅',16)=='甲'
    assert duty('寅',6)=='丙' and duty('寅',15)=='甲' and duty('酉',3)=='庚' and '庚' not in CANG['酉']
    assert (duty('卯',3),CANG['卯'])==('甲','乙')
    # 保留原文例和自设对照，禁止由同一互换结构推算吉凶。
    assert all(x in CYCLE and y in CYCLE and exchange(x,y)
               for x,y in [('甲申','庚寅'),('壬午','丁亥'),('丙子','癸巳')])
    assert opposite('甲申','庚寅') and not opposite('丙子','癸巳')
    assert opposite('甲寅','庚申') and not exchange('甲寅','庚申')
    assert all(read_pair(s,d,m)==pair for _,s,d,m,pair in WITNESS)
    assert WITNESS[0][-1]!='木金' and WITNESS[1][-1]==RECORDED
    assert WITNESS[2][-1][::-1]==WITNESS[3][-1][::-1]==RECORDED
    # 同一恒定宫内，度数变化改界主而不改宫主；仅为对照，非另一张实盘。
    assert read_pair('室女',5,0)=='水水' and read_pair('室女',11,0)=='水金'
    # 《星学大成》卷三亥生、丑命例，标签次序按原文，绝不充当四柱月建。
    assert [ZHI[(1-i)%12] for i in range(12)]==list('丑子亥戌酉申未午巳辰卯寅')
    # Firmicus II.29 明列镜宫。仅比宫名，原文尚要看度数。
    reflected = group(BRANCH[i]+BRANCH[j] for i,j in [(2,3),(1,4),(0,5),(11,6),(10,7),(9,8)])
    he=group('子丑 寅亥 卯戌 辰酉 巳申 午未'.split())
    hai=group('子未 丑午 寅巳 卯辰 申亥 酉戌'.split())
    assert len(reflected)==6 and not reflected & (he|hai)
    assert group(BRANCH[i]+BRANCH[i+6] for i in range(6))==group('子午 丑未 寅申 卯酉 辰戌 巳亥'.split())
    assert group(BRANCH[i::4] for i in range(4))==group('寅午戌 巳酉丑 申子辰 亥卯未'.split())
    # BPHS 46.12–16 按 Krittika 起，示意用时长分数，不用角度近似代替时长。
    lords='日 月 火 罗睺 木 土 水 计都 金'.split()
    assert Counter(lords*3)=={p:3 for p in lords} and (6*(1-1/4),6*(1-3/4))==(4.5,1.5)
    print('两种查法各覆盖60柱',dict(Counter(r[8] for r in rows)))
    print('司事干在另一表未列（只比较明写干名）', {k:v for k,v in extra.items() if v})
    print('三分组4/4、对宫6/6、镜宫与六合及六害分别0/6。仅比较固定宫名配支。')
    print('P.Berl. 9825 五处宫、界主核查', [(w[0],w[-1]) for w in WITNESS])
    print('局部核查通过，未据此选择规则或判定传播。')

def render(rows):
    handle=StringIO(newline='')
    writer=csv.writer(handle,lineterminator='\n')
    writer.writerow('黄道宫名 对照支 界序 起度 止度 界主 依干五行试配 依纳音试配 两种读法 藏干只列成员'.split())
    writer.writerows(rows)
    return handle.getvalue()

if __name__=='__main__':
    arg=argparse.ArgumentParser(description=__doc__)
    arg.add_argument('--export',type=Path,help='另写一份 UTF-8 CSV，须是新路径')
    cfg=arg.parse_args()
    data=table()
    check(data)
    output=render(data)
    if cfg.export:
        with cfg.export.open('x',encoding='utf-8',newline='') as fh:
            fh.write(output)
    else:
        assert Path(__file__).with_suffix('.csv').read_text(encoding='utf-8')==output
        print('60行与随附CSV完全相同')
