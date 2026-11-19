# P93→P94最短接续｜命宫明确、命度不装唯一、旧三模型冻结与E3门禁
2026-11-19 [ChatGPT-Web]；分支chatgpt/astrology-lineage，前HEAD b7508ae380fee6f2649ce5987dd81b4d40c8297b。
1. P52/P53/P55重复发现已去重：四宫120格、same/next/1106赤道等弧竞争、P52危十→张十三/张十二/张十一都是前案，P93**不是**首次发现、不是E3盲测。张果365.25与三辰通载365.2550两古周天数也早存在，今补差分=0.005古度/全周，条件下远小于一整列。
2. 新稳定可调用文件实验/历推P93_安命宫度证据守门接口_chatgpt.py；本地Python3 --test 10项全PASS，无第三方依赖，默认输出5组JSONL。palace_count(A,h)仅按P90三古例M=(A+3-h)%12输出TEXTUAL_RULE_CONDITIONAL；degree_map没选mode→MODEL_NOT_SELECTED、degree=null。
3. 指定same/next只给四宫120格二手局部表结果CONDITIONAL_SECONDARY_TABLE；目标未转UNKNOWN_TARGET_TABLE、宿度不在表OUT_OF_PARTIAL_ROW、来源第30格后移OUT_OF_DOMAIN不许补跨宫；古字疑读标glyph_uncertain。指定red_1106_mixed_epoch才按P52红宿旧算法得到CONDITIONAL_MIXED_EPOCH_MODEL、Decimal半入取整，明确跨历元混用。
4. 三模型源太阳子、出生酉、命午：虚六→星六/星五/星五；女三→柳五/柳四/柳四；P52旧危十→张十三/张十二/张十一。第30格女二 next→OUT_OF_DOMAIN。童限张十一临时19 vs书20、柳三表外仍保留。
5. e3_gate需独立出生年、日历月日、唯一时支、出生地、时基、太阳坐标历元、原命宿度、原叶索引、独立证人和预先冻结的模型修订；缺一BLOCKED_E3，齐备也只READY_FOR_HOLDOUT_NOT_SCORED。乙卯九月14胃土十五缺多个字段绝不E3。
6. 仍未读1726清卷569原图小字，remote CI NOT_RUN，主干不改，E3历史独立实盘/E4真实采用/E5传播待证。P94寻找不依赖拟合的真实命度古盘，或接受明确宿界历元和原表版本的输入替换二手表；不可再将P52旧成果重新包装。
本轮备忘/源证/脚本/本凭证以及research-log、状态、看板均已落盘；最后SHA见GitHub HEAD。
