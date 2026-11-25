# P432 原始证据与计算记录
- Burgess 1860, III.9–12, pp.244–246，https://upload.wikimedia.org/wikipedia/commons/2/2b/Translation_of_the_S%C3%BBrya-Siddh%C3%A2nta%2C_A_Text-Book_of_Hindu_Astronomy%3B_With_Notes%2C_and_an_Appendix_%28IA_jstor-592174%29.pdf （电子层 L2793–2826）。原文数为600周期、bhuja×3/10；1860算例20°24′38.67″，注释指出方向规则不足及潜在异读，不能把符号唯一锁定。截图index166返回超限44540263字节，S1不增加。
- Sastri 1861 III.9–10，https://en.wikisource.org/wiki/Page:English_translation_of_the_Surya_Siddhanta_and_the_Siddhanta_Siromani_by_Sastri,_1861.djvu/39 L101–107，独立译本确认600、±27°和3/10；电子转录未校。
- Swiss Ephemeris 2.10.03 文档 https://sources.debian.org/src/libswe/2.10.03-3.1/doc/swisseph.md L8979–9038；SE21为499年均春分零点，SE28为现代正交Revati 359°50′，而原书Revati为极黄经。文档明确指出Citra/Revati原始星位不完全兼容，现代星锚非古原算法。
- 冻结P429 blob 5769cf5077fffcccd2671037ae464dccb0e1e77c；P431 blob 6e6f3e96e9ba6cb74df6b2d2113a1c698adaaede。实际Python手录核心运行2.10.03，Kali JD588465.2894907407。旧窗三候选符号水6211/6213/6210、金6986/6960/6961、火6597/6916/6182、木6804/6879/6611、土6862/6939/6639，MAE及H复现。没有独立执行P431整个现代正控程序。
- 古摆动1860值20.41074174871418°=73478.67029537105″；Kali3600 JD1903396.8128240742，儒略499-03-21 07:30:28 UT。古正向改正窗首末724:3.371651701/3.956442610；763:3.956647943/4.211467296；780:4.211631563/4.511419038；800:4.511624371/4.811411846；820:4.811617179/5.111404654°。
- 实际输出的各窗/星MAE见CSV。旧窗35065，新窗7305。未使用历史出生或古观测记录作为验证。整合入口另存尚未逐字执行，远CI未跑。
