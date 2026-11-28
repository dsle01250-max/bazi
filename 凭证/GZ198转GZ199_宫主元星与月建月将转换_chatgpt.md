# GZ198 → GZ199
先读实验/GZ198_日月五星四余干支信息接口_chatgpt.js、实验/GZ198_干支信息接口实际输出_chatgpt.json、备忘/增量备忘_20261129_GZ198_连续星历与干支信息接口_chatgpt.md。
# GZ198 连续星历与干支信息接口
GZ198 实际V8执行：冻结GZ177/GZ190全D1+E extended/chordBlend条件月道、GZ197五星（木星移植GZ194日差）、GZ193四余、P273授时固定黄道宿宽及十二次黄道宫界、GZ33 D/Z宫主表、GZ126纳音公式。GZ190源仅加导出、年份N250/251/252/310/311，获得1826个唯一民日样本；太阳为原模型岁内盈缩，月共用宫宿统计用H+当年冬至锚的零黄纬代理，另独立保留原白道模型动态宿名，不混为同一真实黄经。五星起点外推至22400日，固定锚/按年P273锚两种政策，四余仍按GZ193至后策相位。固定1531年384民日子时夜半，跨60、420、21900、21960日；平气立春/节月及中气月将为条件标签（非古历年柱月柱原刻认证），四柱同日、七曜、纳音与宫宿/D宫主/Z元星/五行星段方向分别统计。仅计算实验，未新增原刻读取或双校；之前原刻数据仅继承归档、非本轮重新认证。无Swiss/独立CLI/CI，外推60年不等于历史星历；无按结果调参，未解决GZ197长期接缝。具体输出见JSON。

[
  {
    "shift": 60,
    "n": 384,
    "labels": {
      "day": 384,
      "weekday": 0,
      "nayin": 384,
      "four": 0,
      "monthGeneral": 0
    },
    "joint": {
      "s": 0,
      "b": 0,
      "D": 0,
      "Z": 0,
      "fiveDirection": 20
    },
    "same": 0,
    "sameG": 0,
    "sameJoint": {
      "s": 0,
      "b": 0,
      "D": 0,
      "Z": 0,
      "fiveDirection": 0
    },
    "sameGJoint": {
      "s": 0,
      "b": 0,
      "D": 0,
      "Z": 0,
      "fiveDirection": 0
    },
    "missing": 0
  },
  {
    "shift": 420,
    "n": 384,
    "labels": {
      "day": 384,
      "weekday": 384,
      "nayin": 384,
      "four": 0,
      "monthGeneral": 0
    },
    "joint": {
      "s": 0,
      "b": 0,
      "D": 0,
      "Z": 0,
      "fiveDirection": 59
    },
    "same": 0,
    "sameG": 0,
    "sameJoint": {
      "s": 0,
      "b": 0,
      "D": 0,
      "Z": 0,
      "fiveDirection": 0
    },
    "sameGJoint": {
      "s": 0,
      "b": 0,
      "D": 0,
      "Z": 0,
      "fiveDirection": 0
    },
    "missing": 0
  },
  {
    "shift": 21900,
    "n": 384,
    "labels": {
      "day": 384,
      "weekday": 0,
      "nayin": 384,
      "four": 201,
      "monthGeneral": 200
    },
    "joint": {
      "s": 0,
      "b": 0,
      "D": 0,
      "Z": 0,
      "fiveDirection": 102
    },
    "same": 201,
    "sameG": 17,
    "sameJoint": {
      "s": 0,
      "b": 0,
      "D": 0,
      "Z": 0,
      "fiveDirection": 57
    },
    "sameGJoint": {
      "s": 0,
      "b": 0,
      "D": 0,
      "Z": 0,
      "fiveDirection": 6
    },
    "missing": 0
  },
  {
    "shift": 21960,
    "n": 384,
    "labels": {
      "day": 384,
      "weekday": 0,
      "nayin": 384,
      "four": 0,
      "monthGeneral": 0
    },
    "joint": {
      "s": 0,
      "b": 0,
      "D": 0,
      "Z": 0,
      "fiveDirection": 67
    },
    "same": 0,
    "sameG": 0,
    "sameJoint": {
      "s": 0,
      "b": 0,
      "D": 0,
      "Z": 0,
      "fiveDirection": 0
    },
    "sameGJoint": {
      "s": 0,
      "b": 0,
      "D": 0,
      "Z": 0,
      "fiveDirection": 0
    },
    "missing": 0
  }
]
结论：同周期标签不保证宫宿、宫主或运动方向全向量回归；静态命理标签是编码内确定量，不等同在天体所在宫界上计算的功能关系。月将半月错位用于下一轮对齐，不据此推出传承。GZ199优先把月建月将和十干禄位/宫主映射作为单独算子，测试旋转/反射与相同四柱加月将后剩余歧义；若实测历史宫界可得，再检验跨版本。E4无新增/E5 OPEN，F2ce/main/master冻结。