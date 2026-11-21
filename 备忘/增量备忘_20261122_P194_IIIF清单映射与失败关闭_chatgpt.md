# P194｜IIIF 清单零基序号映射与失败关闭机制（2026-11-22）
作者：ChatGPT-Web；研究分支 chatgpt/astrology-lineage；承接 P193。

## 新实核记录（非新古刻墨迹）
1. 本轮 web.click 打开 https://sndmp.com/library/quanshu/scan 的“下册 IIIF 来源资料”链接，解析为 https://www.digital.archives.go.jp/api/iiif/4469314/manifest.json 。响应虽标 application/json 但正文没有可供逐 canvas 读取的 JSON；直接 web.open 该 URL 出现不可访问错误。因此**没有**读出下册真实 canvas、图片 service ID 或第195幅原刻。
2. 同页刊明全书馆方影像266、上册129、下册应为137（算术推得，不是馆方 manifest 实际解析数）。195全书序号对应下册第195-129=66幅、若 canvas 顺序完整一致则数组索引65；此映射只属假设验证条件。
3. web.click 同站“上册馆方原图6300px”得到实际URL /api/content/item/da12/C102812178400/iiif/M2019050811103249305_0001.jp2/full/max/0/native.jpg，但网站返回HTTP403；页面默认“馆方对应影像页” /img/4468520 同样403。故 P193 “4468520是上册关联页面编号”现在有直接链接证据，但**它和4469314分别是馆方影像页号/manifest号，不能当同一类型标识进行简单替换**。
4. web.click 同站本站上册2000px首幅 https://sndmp.com/classics/facsimile/quanshu/book-1/0001.jpg 实见上册封面和色卡；该幅没有命盘，不作新样本。
5. https://changxianyi.com/guji/ziwei/nanyang-ming-seven-volumes-20261112/juan-06/ 确认卷六第193—250幅并列第195幅“查看原图”，但是点击目录项仍只返回本页HTML目录，无新的像素和原字转录。
6. 容器内实际 Python urllib 请求下册 manifest 返回DNS解析失败（Errno -3，非远端HTTP404）。不可推出官方资源不存在。web直接开通道同样无法供逐canvas解析。
7. 此前推定 book-2/0065.jpg 和0066.jpg 均没有由实际HTML锚点抽取的确定路径，继续排除为未经来源确认的URL。

## 可复算工具（本轮真正新工程成果）
新增：
- 实验/P194_IIIF_canvas精确映射与来源门禁_chatgpt.py
- 实验/test_P194_IIIF_canvas_chatgpt.py

支持IIIF Presentation v2 sequences[0].canvases 和v3 items；先校验预期canvas数137、页号边界、零基偏移，再从painting annotations中读取图片URI，不猜测图像路径。若清单缺失、版本异常、图片URL含混或非HTTPS，则输出 BLOCKED_NO_VERIFIED_CANVAS 并以退出码2失败关闭。
成功的最高状态亦只能为 CANVAS_LINKED_PIXELS_UNVERIFIED，标注pixel_verified=false、historical_characters_verified=false、independent_historical_birth_record=false。该工具**不**进行古字转录、文件SHA256取证或manifest来源真实性鉴定；这些须作为下一阶段的独立门禁。
本地实际执行8项unittest均PASS，包括IIIF v2/v3索引66、清单长度错误、图片链接缺失、未知版本、非HTTPS链接、边界上/下册；仅合成fixture E1，不代表官方清单已验证。
实际执行“python 实验/P194_IIIF_canvas精确映射与来源门禁_chatgpt.py https://www.digital.archives.go.jp/api/iiif/4469314/manifest.json”得到BLOCKED_NO_VERIFIED_CANVAS，原因DNS未解析，退出码2，非古印取证成功。

## 层级/后续
第193幅仍 BLOCKED_SOURCE_RESOLUTION；第195幅为 MANIFEST_LINK_VERIFIED_CANVAS_UNAVAILABLE，尚未达页级S0（真实canvasID）。原刻S1新增读取0；E3真实古人0；E4/E5 OPEN；四卷《捷览》原三例S1=0；P114/P117/P120冻结；未执行远程GitHub CI/Node，不改主干。
下一轮P195优先在能联网取得JSON的执行环境运行本脚本，保存原manifest SHA256/metadata和canvas65 image URI，再获取像素、图像SHA256与同版视觉核验；若受阻转书格原色影印PDF或别馆藏但保持原书异本隔离。禁止把工具模拟通过升格古史实证。

## 可复核公开入口
- https://sndmp.com/library/quanshu/scan
- https://www.digital.archives.go.jp/api/iiif/4469314/manifest.json
- https://changxianyi.com/guji/ziwei/nanyang-ming-seven-volumes-20261112/juan-06/
- https://www.shuge.org/view/zi_wei_dou_shu_quan_shu/
