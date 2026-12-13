# GZ1263 状态与日志增量

- 日期：2026-12-13；前驱：5907750c47102aa8f2287b01584d36433a3456dd；仅 ChatGPT 研究分支。
- 研究问题：1113年《宿曜運命勘録》原版面可达性，优先执行 GZ1262 滚动摘要指定的两条馆藏路线，不重复日期或星历计算。

## 实际检索及新增证据

1. 国立公文书馆 216-0001：检索 https://www.digital.archives.go.jp/file/1246345.html 及 https://www.digital.archives.go.jp/search?fond=1246345 的索引，后者为2285条（含父级），前者2284条细目。日文题名、卷908及内阁文库组合检索未定位目标细目；page=19/20/21 和 .html?page=20 的网页读取均失败。不能说馆藏中不存在目标，也未遍历2284条。Commons 检索证实已有该馆藏若干独立文献和目録1/2扫描（例如 https://commons.wikimedia.org/wiki/File:NAJDA-216-0001_続群書類従目録2.pdf），未找到目标文件；未读目录PDF，不能据此判目标缺佚。
2. 宫内厅 https://shoryobu.kunaicho.go.jp/Toshoryo/Detail/1000168440695 ：目录确认为卷908、宿曜運命勘録/本命抄/建天全書，第一项模写，写真帐616。依次实点三个外部入口，取得精确 manifest URL：
   - https://clioapi.hi.u-tokyo.ac.jp/iiif/81/tdata/zokugun/zokugun0851-0921/51/manifest
   - https://clioapi.hi.u-tokyo.ac.jp/iiif/81/tdata/zokugun/zokugun0851-0921/52/manifest
   - https://clioapi.hi.u-tokyo.ac.jp/iiif/81/tdata/zokugun/zokugun0851-0921/53/manifest
   Mirador viewer 三条可解析链接但无文字内容，直开三个 manifest 均不可访问；本地 Python requests 对51的访问出现DNS解析失败（非远端HTTP状态）。未取得JSON、canvas数量、影像或页码，不推断51/52/53分别对应哪篇。
3. **新增精确在线出版版定位**：CiNii Books https://ci.nii.ac.jp/ncid/BN07324924 文字层1186–1193明确列出《宿曜運命勘録》（JKBooks Web版群書類従・続群書類従第31輯上・雑部，2014.10）。条目链接140指向 https://japanknowledge.com/lib/display/?lid=91021V620435 （CiNii 跳转参数中取得）。实际点击和直接访问均不可读，未取得原页；不能将馆藏链接等同原证。
4. JapanKnowledge 官方 https://japanknowledge.com/contents/gunshoruiju/hanrei.html 和 https://japanknowledge.com/contents/gunshoruiju/feature.html 说明此产品包含续群书类从86册，整册扫描与文本对应；底本为订正三版五刷以后（https://japanknowledge.com/contents/gunshoruiju/）。东京大学附属图书馆 https://www.lib.u-tokyo.ac.jp/ja/library/contents/database/318 明确提供 JapanKnowledge Lib 路线，学習院 https://www.gakushuin.ac.jp/univ/glim/db/db_about/Web-ban_gunrui.html 说明需登录。故新路径为**具体条目、版面扫描产品与机构访问方式均已定位**，未验证任何订阅账号或页面正文；与宫内厅模写本是不同版本层。
5. 备用研究资料：思文閣 https://www.shibunkaku.co.jp/publishing/list/4784206256/ 目录确认桃裕行著作集第8卷含《宿曜勘文集》，未取得正文，不据此断定收录1113全文。英文 Jeffrey Kotyk 词条 https://www.academia.edu/12166155/DDB_Sukuy%C5%8Dd%C5%8D_%E5%AE%BF%E6%9B%9C%E9%81%93_Japanese_Buddhist_Astrologers_ 检索结果亦并列12/25与165428；只是二级转述，未查独立版本链，不作新的独立原证。

## 结论与边界

- 原影未取得；1113日期/干支与积日一日矛盾的责任点仍OPEN，沿用GZ1262，不作新的双日界或星历结论。
- 新增的是可精确定位的数字出版版条目和访问方式，证据等级是目录/产品说明，不是古籍原字。
- 两条公开馆藏路线在当前读取环境内受阻，不意味着资源对普通浏览器不可用。无新数学实验；不重复10项日期与交点断言。
- 下一步：优先用合法机构订阅访问 JKBooks 精确条目，获取《宿曜運命勘録》429–434及卷908相邻435–438页；若页码有版次漂移按篇名/版面定位。先核日期、干支、时刻、积日、九曜及图，不以全文OCR替代扫描。无订阅时采用既有纸本/馆藏复制路线；不无限重试已失败入口。若无法取得，封存本个案原证缺口，动态选择另一有原证且能复用当前坐标/积日模型的个案继续主线，不将本个案的OPEN当作全部项目阻塞。
- 本轮无全量CI触发需求，不新增逐GZ接续凭证。滚动摘要原位更新，永久记录与之一起提交；不删除历史或其他分支。
