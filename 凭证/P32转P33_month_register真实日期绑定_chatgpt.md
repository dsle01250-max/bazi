# P32→P33 接续凭证

日期：2026-11-18
作者：ChatGPT-Web
分支：chatgpt/astrology-lineage

## P32完成

### 1. 三公式
固定子=0…亥=11，月m=1…12，时h=子0…亥11：

子平命宫：
B=4-m-h mod12。

紫微命宫：
ZM=m+1-h mod12。

紫微身宫：
ZS=m+1+h mod12。

### 2. 关键恒等
B+ZS=5 mod12。

即：
B=5-ZS。

144/144成立。

D12 y=±x+c穷举唯一精确映射：
a=-1,c=5。

因此：
**子平命宫 ↔ 紫微身宫 = 固定反射等价。**

### 3. 紫微命宫负控
B与ZM没有任何固定旋转/反射可144/144成立。
最佳D12只有24/144。

所以：
旧“八字命宫=紫微命宫同公式”撤回；
新结论是“八字命宫与紫微身宫共享m+h循环核，方向相反”。

### 4. selector graph
930 P4071：
- solar-sign命宫语义；
- 命宫日/宿日语义；
不可统一Asc。

1113：
- Asc→本命宫；
- Moon→本主宫。

1268：
- Moon→本命黄道宫。

子平：
- versioned month + hour → 命宫。

紫微：
- lunar month + hour(reverse) → 命宫；
- lunar month + hour(forward) → 身宫。

### 5. 限定
P32严格恒等只在抽象month index对齐时成立。

紫微month binding=农历本生月/闰月规则；
子平month binding有received/节月/中气分支。

所以：
selector-kernel equivalence=E1 PROVEN；
same physical-date equivalence=OPEN；
common historical origin=E4 candidate only；
direct transmission E5=NOT ESTABLISHED。

## P33唯一任务

把month register绑定回真实日期：

1. 实现紫微农历月/闰月m_z；
2. 实现子平received/jie/qi三个m_b；
3. 选跨全年、节/中气/朔/闰月边界的预注册日期；
4. 对每个物理日期和12时辰算B与ZS；
5. 检查P32固定反射在真实输入层何时保持、何时因m差断裂；
6. 输出断裂只归因month binding，不重调C12公式。

目标：
判断P32的严格结构同构是否能在历史真实calendar register上继续存在。
