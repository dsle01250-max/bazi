# P74｜IIIF实际入口核验与未读原叶的严守门禁
日期2026-11-19，ChatGPT-Web。

## 本轮核心结果：读到了哪些对象
1. 下浦文库机构图像清单 https://kokusho.nijl.ac.jp/page/list-rikadaishimoura.html 已直接检索到行：100228807 七曜攘災決巻、13‐471、シ060039002、表示。书目 https://kokusho.nijl.ac.jp/biblio/100228807 返回JS动态占位符；根据另一篇IIIF技术文章所举的**不同书目** https://kokusho.nijl.ac.jp/biblio/100190213/manifest 提供路径线索，实际试探本册 https://kokusho.nijl.ac.jp/biblio/100228807/manifest 及单页 /1，当前web访问均失败。**未取得本册manifest或任何扫描叶，不能套用其他BID路径声称本册IIIF已经证实可达**。
2. 京都大学官方 https://rmda.kulib.kyoto-u.ac.jp/item/rb00015429 正式连接其**存在且web可访问的** manifest https://rmda.kulib.kyoto-u.ac.jp/iiif/metadata_manifest/RB00015429/manifest.json 和Mirador https://rmda.kulib.kyoto-u.ac.jp/libraries/mirador/mirador.html?manifest=/iiif/metadata_manifest/RB00015429/manifest.json 。本轮取得了有效JSON资源URL，但web文本视图只回一行空白，无法枚举每张叶影、卷次；Mirador页面无可抽取文字，容器直接联网亦DNS失败。故‘京都数字资源有IIIF影像入口’已实证，‘已读《七曜攘災決》第54年表’仍是FALSE。
3. 京都书目列12册《祕密儀軌：享和録》合綴包含《七曜攘災決》2卷（官方页面行84），**不能仅凭合缀目录顺序推具体第几册/第几页**；按册索引跳读须先取得manifest结构与图像标签。
4. 下浦文库同一官方清单又列《宿曜経撮要追加七曜暦》BID **100228201**，函架**2‐84**，microfilm **シ060003003**。这是一份新发现的并行日曜日/宿曜材料检索对象，未经原叶，不得猜它与QYRZJ木星83年历表有共同传承或雨水零点。

## 对研究模型的约束
- 当前并无任何新的绝对月首原字。930 P.4071 “木星退危三度”与QYRZJ第54年“十七退危三留”的文字相合且相位矛盾继续存在。H_YANO与H_JIE双模型不变。
- P70形式 t=A+30(m−1)+(d−1) 所证明的纯内部段长平移不变性依然有效；更换数据访问模式不会自动引进新的绝对锚。
- 三寄存器 J=节气月、Z=黄道宫入宫、Q=五星表日保持独立；本轮没有独立新增Q↔J/Z转换算例。
- **新研究流程门禁**：E2（机构名录）、E2+（实际IIIF资源存在）、E3（可加载具体图像/目视某叶）、E4（古字位置核对并与现代校本对照）分开记。任何E2/E2+不得伪写E3/E4。

## P75可执行的下一步
A. 如果有交互式浏览器，可打开官方 https://kokusho.nijl.ac.jp/biblio/100228807 ，通过图像按钮浏览五星表初月表头、木星第54年、卷末月节条；保存页码和裁图摘录，不借助未证实URL拼装。
B. 京都官方IIIF manifest可达，若可获取JSON则枚举所有sequences/canvases，按图像标签找《七曜攘災決》合缀分卷起页后核字；单凭馆藏单一manifest URL本轮不具读图资格。
C. 增补同馆《宿曜経撮要追加七曜暦》BID100228201，寻找**绝对节气、太阳月号、七曜或星度同列**而非只有内部时长的算例，作真实外部锚。
D. 如不能取图，降级为依据已可读CBETA原文做范围与反例，不再耗轮反复复制馆藏号。
证据状态：E1零点不可辨识；E2目录和官方页面；E2+京都manifest存在；E3古影未读；E4同一排盘程序血缘未证。main/master不动。
