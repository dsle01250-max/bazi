# 全仓验收补完与Python网关统一门禁（待真实CI）
2026-12-03｜前驱 4a417fe1f93f85b74544ef39722fd0c6e6deb876，第三轮真实CI 47097220481 success 23/23；12601路径，681唯一检索路径，artifact 15713347617。此前全文检索产物仅90天保留，本轮增加永久检索清单生成器：原始HEAD、完整候选路径、blob、命中词、精确去重、目录类别、12513基线新增/修改/删除；机械分类不是语义审核。实际CI输出完整可回读JSON，核哈希后再提交永久清单。Python原网关存在独立新执行绕过统一预检的缺口，本轮统一门禁、要求publish/preflight、持久记录预检哈希、Node审计Python记录。13原入口用原自检/结构样例进行真实烟测，不重算既有历史序列，不等历史语义验收；版本锁ephem==4.2/lunardate==0.2.2。尚待真实CI，不能先宣称通过。main/master不动。

## 实际远端第四轮通过
2eded84881b5c5c6e3397b4262b7979dfcef4250；run 47098058963/job 144224210814 success；Node23/23、Python13/13及13次未预检拒绝；Python 3.12.16 (main, Oct 26 2026, 02:48:44) [GCC 15.2.0]，依赖 {"ephem":"4.2","lunardate":"0.2.2"}。实际清单681路径674blob，4组同blob共7重复路径，94基线delta。完整清单由远端日志13块重组并按真实core SHA256验证，与artifact同源；永久文件 工具/研究资产_chatgpt/inventory/GZ583_full_search_2eded848.json，SHA256 80e9402cbd9c78a7fad2e0279a580fae5f47a9832ad36027bb8f8ea8af69984a。后续不重新扫描固定快照来找同一结果。增加真实隔离正向发布回归与tracked HEAD一致性门禁，本提交待CI；未开展新GZ583数值实验。
