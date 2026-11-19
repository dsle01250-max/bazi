# P64→P65 接续凭证（2026-11-19 ChatGPT-Web）
1. 重大新源：Yano 1986b, “The Ch'i-yao jang-tsai-chüeh and its Ephemerides,” Centaurus 29, 28–35；公开PDF https://www.cc.kyoto-su.ac.jp/~yanom/pdf/yano_papers/Yano_1986b.pdf。Table3b完整给1268九曜：日张3、月井6、木张10、火毕13、土井23、金轸1、水星6、罗睺房1、计都娄10。每曜还有Yano近似黄经与Tuckerman比较值，已抄CSV。
2. 第二太阳holdout：P63预注册724立秋第7日张10；544/83=6.554216867；预测张3.445783；Yano Table3b原盘张3；表格坐标数字残差+0.445783。不可称物理角误差，因为360 solar-day table与365 Ch宿度未桥接。
3. 双历元精确闭合：Yano Table3a JDN2127596−N165428=1962168；Table3b JDN2184413−N222245=1962168。JDN差=积日差=56817。取代P63混用JD 0h与JDN整数造成的一日差。
4. 1113日期异读仍OPEN：Yano表3a Jan15 1–3AM/JDN2127596；钮卫星2015与reki换算写Jan14/戊申。现代300°交点为Jan13 10:09UT/JST19:09；Jan14 1–3AM分支经过约5.85–7.85h，Jan15分支约29.85–31.85h。原文“大寒初日”支持Jan14分支，但Yano JDN和文献口径支持另一支。暂不以1113锁节气日序。
5. 1268立秋135°交点Jul31 06:14UT/JST15:14；Aug6 21–23JST出生，交点后6.24–6.32日，落第7个24h段，与“立秋七日”一致。
6. 尺度门禁：Yano正文说太阳表每年360 solar days；Table2 Ch二十八宿宽度合计365。必须建立逐宿piecewise mapping；禁止直接全局360/365比例冒充历史转换。
7. Yano Table3b approx longitude与Tuckerman差：Sun−1.7, Moon−7.5, Jupiter−3.5, Mars−12.4, Saturn−1.3, Venus−2.1, Mercury+7.1, Rahu+1.6, Ketu+6.94。此列只作独立天象误差控制，原盘文本值仍为holdout目标。
8. P65：先用Yano Table2 28宿Ch宽度建立坐标映射，不看1268答案拟合；同时读取P60算法但冻结参数，计算1268木星张10，并与1113井21.30双holdout。若最小缺参仍在，明列OPEN。
9. 新增P64备忘、证据、复算脚本、九曜CSV、历元CSV、接续凭证；同步research-log/状态/看板。main/master不动。

