# P89 文献证据与复算来源分账（2026-11-19）
[ChatGPT-Web] witness_status / mechanical_status / claim_stage 独立表示。

1. Bill M. Mak (2014) “The Yusi Jing: A Treatise of ‘Western’ Astral Science in Chinese and Its Versified Version Xitian Yusi Jing,” SCIAMVS 15:105–169, paper p140, PDF image index35，本轮web.screenshot**真实目验**：原诗“但問生時日宿宮，加向時辰迴視東。天輪轉出地輪上，卯上分明是命宮”及旁注英文把日出后双时与天/地盘解释为黄道/地平。https://www.sciamvs.org/files/SCIAMVS_15_105-169_Mak.pdf 。witness_status=校论文印页原诗，不是唐原写本；mechanical_status=算法句法候选；claim_stage=E2史料/可证伪模型。
2. 《五行精纪》卷28《起命宫例》识典电子文本 https://www.shidianguji.com/book/NGJ8922621209348/chapter/1lnvyw4kwhanc ，搜索页面可见“凡起命宫，看当生太阳在何宫……约法正月太阳在子，二月在亥，一月一移”。witness_status=电子古籍，版本页影尚无；mechanical_status=太阳宫与月序代理两分支；claim_stage=E2来源，未证历史血缘。
3. 《事林广记》续集卷11《起安命例》维基文库 https://zh.wikisource.org/zh-hans/事林廣記/續集/卷11 ：“将当生时就本宫数去顺行逢卯”及“又看太阳星在卯上第几度……命度……皆以太阳入宫深浅为准”。witness_status=电子整章，未得早印本；mechanical_status=宫/度双输出源线索，编码版本不明；claim_stage=E2史料提示。
4. 《苏利耶悉檀多》Burgess第3章3.43–3.47英译 https://www.swaveda.com/texts/surya-siddhanta/3/ ：兰卡正球星座升时、地方升差、当前宫部分已行度数等；witness_status=历史英译电子全文，未查原梵语异本；mechanical_status=当地升时函数已明确描述；claim_stage=E2比较，未认同源。
5. P88已固定1113/1268历史日期与Swiss trueAsc 229.750679°/34.102557°，研究记录在本仓库凭证/P88转P89_1113与1268历史命宫真Asc月宫条件验证_chatgpt.md；本轮用几何太阳中心升起、Sun在上一日出时刻位置作为明确新条件，与P88真Asc输出接续；E1后验计算；不复写原古命盘文献。
6. 实验/历推P89_太阳宫双时近似与当地升时表_负控_chatgpt.py 本轮container Python实际执行：2880 synthetic grid +1440 local boundary table全部PASS，历史1113/1268 Swiss条件数据PASS。具体已执行Python代码保存在该文件；远程GitHub CI未跑。
