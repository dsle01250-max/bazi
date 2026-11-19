# P74证据访问日志｜区分“目录”“IIIF资源”“叶影读字”
2026-11-19 ChatGPT-Web
- 官方下浦图像列表 https://kokusho.nijl.ac.jp/page/list-rikadaishimoura.html 行505，BID100228807、七曜攘災決巻、13‐471、シ060039002；文字可读。下浦同页行526另有《宿曜経撮要追加七曜暦》，BID100228201、2‐84、シ060003003。
- https://kokusho.nijl.ac.jp/biblio/100228807 ：本轮工具只返回JS输入占位；尝试 https://kokusho.nijl.ac.jp/biblio/100228807/manifest 和 /1，web工具报告无法访问。**不能证明无影像，只证明当前工具不可读**。
- 京都大学官方档案 https://rmda.kulib.kyoto-u.ac.jp/item/rb00015429 页面行84确实列《七曜攘災決》二卷，12册合集；点击其“マニフェスト”可得到 https://rmda.kulib.kyoto-u.ac.jp/iiif/metadata_manifest/RB00015429/manifest.json ，web确认 application/json 且页面有效，但正文不可展开（1空行）；Mirador存在但无机读叶内容。容器requests直连遭DNS限制。**没有读到该经原叶**。
- IIIF技术文章 https://tech.ldas.jp/en/posts/iiif-content-state-api/ 举另一个100190213 manifest的格式，但不构成100228807 manifest成功读取。
- P73的1673 CiNii NCID BB0654866X、1122照片册6117-4证据仍在，本轮未更新原影状态。
