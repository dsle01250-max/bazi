#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P5b: same modulo-12 annual shift; DIFFERENT historical natal anchors.
Chinese source: P.Ch.4071 930, ages 1/49/50/55/60 as scholars transcribe.
Cross-trad: Greek/Arabic annual profections, documented by Paulus, al-Qabisi IV.8;
Tajika later comparison. Similarity is E1/E2, NOT E5 transmission proof.
"""
ZODIAC='白羊 金牛 双子 巨蟹 狮子 室女 天秤 天蝎 人马 摩羯 宝瓶 双鱼'.split()
T1299_RULERS='火 金 水 月 日 水 金 火 木 土 土 木'.split()

def annual_sign(first_sign,year_of_life):
    assert first_sign in ZODIAC and year_of_life>=1
    return ZODIAC[(ZODIAC.index(first_sign)+year_of_life-1)%12]

def annual_lord(sign):return T1299_RULERS[ZODIAC.index(sign)]

def main():
    for a in range(1,73):
        # Ordinary completed-age notation: first year of life = age 0-1;
        # ordinal Chinese 虚岁1 / Greek "first year of life" are both index 0.
        assert annual_sign('天蝎',a)==ZODIAC[(7+(a-1))%12]
        assert annual_sign('天蝎',a)==annual_sign('天蝎',a+12)
    recorded={1:'天蝎',49:'天蝎',50:'人马',55:'金牛',60:'天秤'}
    assert all(annual_sign('天蝎',a)==v for a,v in recorded.items())
    # 930: original 申16 true Asc Pisces; scholar's emended 辰08 Scorpio;
    # natal Sun Libra, textual Moon Virgo, modern true Moon Capricorn.
    anchors={'D:房宿→命宫':'天蝎','ASC_原申16':'双鱼',
             'ASC_校辰08':'天蝎','太阳宫':'天秤',
             '文本翼月宫':'室女','现代真实月宫':'摩羯'}
    for a in (1,2,49,50,55,60):
        print('AGE',a,[(label,annual_sign(z,a)) for label,z in anchors.items()])
    assert annual_sign(anchors['ASC_原申16'],50)=='白羊'
    assert annual_sign(anchors['D:房宿→命宫'],50)=='人马'
    assert annual_lord(annual_sign('天蝎',50))=='木'
    assert [(a,annual_sign('天蝎',a),annual_lord(annual_sign('天蝎',a)))
            for a in range(49,61)][0]==(49,'天蝎','火')
    print('P5b PASS: same annual modular operator; anchor choice not identified')
    print('No ancient 930 individual annual lord-of-year glyph used as validation')
if __name__=='__main__':main()
