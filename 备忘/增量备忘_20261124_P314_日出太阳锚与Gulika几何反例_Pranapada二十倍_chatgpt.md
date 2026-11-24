# P314 日出太阳锚与真实上升点拆解

P314｜BPHS现行电子梵英转录3.66–74、5.2–5：Gulika为昼夜八分土星格起点地方上升，Pranapada以日出时长换算pala/15宫，加太阳与宫型0/240/120度；Bhava每5ghati=2h一宫、Hora每2.5ghati=1h一宫。冻结太阳S、t小时，B=S+15t、P=S+300t+C（mod360），P=20B−19S+C，C=240s mod360；P周期72分钟、6分钟一宫，与B 120分钟一宫非同构一一映射。V8实算23,040分钟样本、224 Gulika格起点、17,280代数检查PASS；phi0/20/40/55、二分/二至，B与几何Asc最大差分别2.4666/10.0749/21.8123/38.5025度及2.4666/19.1544/43.1464/76.7602度；Gulika替换为等时投影最大差76.5153度。冻结太阳/匀时角/无折射为合成几何，不是真星历；Pranapada出生太阳vs日出太阳版本分支OPEN，古刻S1/独立史生辰E3/完整史盘E4=0、传播E5 OPEN。Python/真实星历/整库脚本/远CI NOT_RUN。JDN+11/169冻结、171309未锁。见`备忘/增量备忘_20261124_P314_日出太阳锚与Gulika几何反例_Pranapada二十倍_chatgpt.md`及`凭证/P314转P315_日出等时投影与真实上升分离_子平身宫对抗_chatgpt.md`。P315优先将中气月将、固定时辰子平命宫与Bhava做零点/方向/量化边界盲对抗，再紫微身宫；保留早期遁甲版校与敦煌时柱。保护P271/P273/P275/P280–P313、P226/P231/P253/main/master。

## 原始证据（E2电子转录，非古版影页）
- https://vedicpupil.in/library/books/brihat-parashara-hora-shastra/chapter-3?page=2 3.66–74 梵英转录，3.70地方上升、3.71日出、3.72 pala除15；3.71 prana解释不明保留。
- https://vedicastroguide.blogspot.com/2012/08/brihat-parashara-hora-sashtra-chapter-3.html 3.66–74 Santanam电子转录，明确土星格起点和太阳宫型修正。
- https://www.siva.sh/brihat-parashara-hora-shastra/5 5.2–5 梵英电子转录，Bhava和Hora日出太阳锚。
- 单位假定1 ghati=24min、1 pala=24s；15 pala=6min。Pranapada太阳时标并未由3.72唯一指定，冻结实验不裁决。

## 数学
设phi纬度、lambda太阳黄经、eps=23.44°，alpha=atan2(sin lambda cos eps,cos lambda)，delta=asin(sin lambda sin eps)，H=acos(−tan phi tan delta)，昼长D=24H/pi，theta(t)=alpha−H+pi*t/12。地平a cos L+b sin L=0，a=cos phi cos theta，b=cos phi sin theta cos eps+sin phi sin eps；东升根L=atan2(a,−b) mod360。日出L=lambda为每条件断言。Gulika昼t=D*(6−w mod7)/8；夜t=D+(24−D)*(2−w mod7)/8，w=星期日0。与B=S+15t圆差。冻结太阳及匀速时角只是几何消融。P与B二十倍关系只在共同固定太阳锚下成立；太阳宫型边界修正不连续，不能外推为实际升度。

## 实验输出
```json
{
  "rows": [
    {
      "phi": 0,
      "l": 0,
      "day": 12,
      "max": 2.466612,
      "gulikaMax": 2.46433
    },
    {
      "phi": 0,
      "l": 90,
      "day": 12,
      "max": 2.466612,
      "gulikaMax": 2.46433
    },
    {
      "phi": 0,
      "l": 180,
      "day": 12,
      "max": 2.466612,
      "gulikaMax": 2.46433
    },
    {
      "phi": 0,
      "l": 270,
      "day": 12,
      "max": 2.466612,
      "gulikaMax": 2.46433
    },
    {
      "phi": 20,
      "l": 0,
      "day": 12,
      "max": 10.074861,
      "gulikaMax": 9.911307
    },
    {
      "phi": 20,
      "l": 90,
      "day": 13.210608,
      "max": 19.154408,
      "gulikaMax": 19.148734
    },
    {
      "phi": 20,
      "l": 180,
      "day": 12,
      "max": 10.074861,
      "gulikaMax": 9.911307
    },
    {
      "phi": 20,
      "l": 270,
      "day": 10.789392,
      "max": 19.154408,
      "gulikaMax": 18.167595
    },
    {
      "phi": 40,
      "l": 0,
      "day": 12,
      "max": 21.81233,
      "gulikaMax": 21.426055
    },
    {
      "phi": 40,
      "l": 90,
      "day": 14.844554,
      "max": 43.146434,
      "gulikaMax": 42.961988
    },
    {
      "phi": 40,
      "l": 180,
      "day": 12,
      "max": 21.81233,
      "gulikaMax": 21.426055
    },
    {
      "phi": 40,
      "l": 270,
      "day": 9.155446,
      "max": 43.146434,
      "gulikaMax": 42.668308
    },
    {
      "phi": 55,
      "l": 0,
      "day": 12,
      "max": 38.502544,
      "gulikaMax": 38.492897
    },
    {
      "phi": 55,
      "l": 90,
      "day": 17.101021,
      "max": 76.760212,
      "gulikaMax": 76.515319
    },
    {
      "phi": 55,
      "l": 180,
      "day": 12,
      "max": 38.502544,
      "gulikaMax": 38.492897
    },
    {
      "phi": 55,
      "l": 270,
      "day": 6.898979,
      "max": 76.760212,
      "gulikaMax": 76.515319
    }
  ],
  "samples": 23040,
  "gulikaCount": 224,
  "checks": 17280
}
```

## 限制与下一轮
不能据相似命名或两小时步长推定传播。P315应冻结中国月将/月建与宫支编号、时辰日界，检查日出落在卯时假设及不同季节、纬度和月份的量化边界。Gulika同一昼夜半日与星期只产生一个地方点，不是逐出生时辰移动的命宫；没有独立古盘验证。
