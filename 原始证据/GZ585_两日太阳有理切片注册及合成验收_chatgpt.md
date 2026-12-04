# GZ585 两日太阳有理切片注册及合成验收
2026-12-04，固定前驱74061eee55ad4b9ca11e20a6792e5f24e8ed8fbc，CI47335054616 success。


2026-12-04 GZ585续｜REGISTERED_CONDITIONAL_SOURCE_QA_NOT_AUTHORIZED：前驱74061eee55ad4b9ca11e20a6792e5f24e8ed8fbc CI47335054616 success。原证 原始证据/GZ585_两日太阳有理切片注册及合成验收_chatgpt.md；源码 工具/研究资产_chatgpt/jiyuan_historical_solar_slice_v1.mjs；合成QA 原始证据/GZ585_两日太阳有理切片合成QA_chatgpt.json。实际V8 16/16，仅人为W2/1→199/100、winter0+1/2、两日15/16跨气，迭代与闭式同值、同气接缝0、四分支、率分账及反事实、拒绝无效输入；未运行历史fixture。原GZ532有理运算迁移仅所需气锚和两日，年度宿界由同C/4精确有理投影（原浮点等价数学候选，未独立运行原Python对照）；末宿补精确环余仅候选。GZ448刊环存量不重算且与精确日躔异框架显式BLOCKED，不隐式缩放。原UNDECIDED计划不改，31算子、51seed、226现代行和两旧正式结果不动。下一实读新CI精确清单，82同path/blob继承、变更新增审核，真实prepare/finalize NEW/authorize/publish后才运行历史两日；不扩展九道/全历，原刻、整数/E4/E5保持，main/master冻结。

实现关系：原 GZ532 anchors/civil 精确Fraction函数逐式迁移；j=ceil((day-winterJDN-f)/T)-1，选择满足anchorDay<=day<nextAnchorDay的前气锚；L=H+jT+corr[j]+jA/24，夜半锚加rem*(1+v0+可选A/Y)，日率为1+v0+(idx+offset)step+可选A/Y。二项式累积，e_raw与e_effective分别输出。年度表用精确C/4、R末宿补余及投影差，绝对零点以project(0)扣除，按半开区间定位。固定历史包装只接受原计划完全一致字段，并核旧纪日常数；未调用该包装的有效历史输入。合成QA源内实际V8执行，未以历史日期生成B/r。CI新增合成QA；尚未真实新CI验收、未正式授权。刊环只报告BLOCKED，因其C0与零点不同；不声称已得刊环太阳角。旧源与缓存不变。
