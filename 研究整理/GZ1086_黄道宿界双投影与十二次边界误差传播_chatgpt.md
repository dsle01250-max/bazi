# GZ1086_黄道宿界双投影与十二次边界误差传播
元史原生链明确：测定赤道宿次→黄赤率按积度换算→黄道宿次→日躔→入十二次时刻。外部逐宿残差表复用而非新天文计算。两个下游合同结果：
[
  {
    "model": "projection",
    "closureResidual": 2.7755575615628914e-17,
    "rmse": 0.11272596354497423,
    "negativeWidths": [
      {
        "name": "觜",
        "w": -0.020000000000000004
      }
    ],
    "rows": [
      {
        "branch": "卯",
        "host": "氐",
        "u": 1.1452,
        "native": 23.5752,
        "fixedOffsetShift": 0.14,
        "fractionShift": 0.14488804878048783
      },
      {
        "branch": "寅",
        "host": "尾",
        "u": 3.0115,
        "native": 53.591499999999996,
        "fixedOffsetShift": 0.21000000000000002,
        "fractionShift": 0.21671086350974933
      },
      {
        "branch": "丑",
        "host": "斗",
        "u": 3.7685,
        "native": 81.88850000000001,
        "fixedOffsetShift": 0.18,
        "fractionShift": 0.16876033233915635
      },
      {
        "branch": "子",
        "host": "女",
        "u": 2.0638,
        "native": 110.55380000000001,
        "fixedOffsetShift": 0.009999999999999981,
        "fractionShift": 0.011855935251798542
      },
      {
        "branch": "亥",
        "host": "危",
        "u": 12.6491,
        "native": 141.2666,
        "fixedOffsetShift": -0.010000000000000016,
        "fractionShift": -0.010000000000000016
      },
      {
        "branch": "戌",
        "host": "奎",
        "u": 1.7363,
        "native": 173.9638,
        "fixedOffsetShift": -0.04000000000000001,
        "fractionShift": -0.023482316731953
      },
      {
        "branch": "酉",
        "host": "胃",
        "u": 3.7456,
        "native": 206.20309999999998,
        "fixedOffsetShift": 0.23,
        "fractionShift": 0.19683213156230234
      },
      {
        "branch": "申",
        "host": "毕",
        "u": 6.8805,
        "native": 236.228,
        "fixedOffsetShift": -0.010000000000000009,
        "fractionShift": -0.05587000000000001
      },
      {
        "branch": "未",
        "host": "井",
        "u": 8.3494,
        "native": 264.5269,
        "fixedOffsetShift": -0.16,
        "fractionShift": -0.24879477924589108
      },
      {
        "branch": "午",
        "host": "柳",
        "u": 3.868,
        "native": 293.1855,
        "fixedOffsetShift": -0.38,
        "fractionShift": -0.3740492307692308
      },
      {
        "branch": "巳",
        "host": "张",
        "u": 15.2606,
        "native": 323.8881,
        "fixedOffsetShift": -0.39999999999999997,
        "fractionShift": -0.3485308600337268
      },
      {
        "branch": "辰",
        "host": "轸",
        "u": 10.0797,
        "native": 356.5872,
        "fixedOffsetShift": -0.15999999999999998,
        "fractionShift": -0.07398655999999997
      }
    ],
    "statsFixed": {
      "lo": -0.39999999999999997,
      "hi": 0.23,
      "minimax": 0.315,
      "bestCommonShift": -0.08499999999999998,
      "rmse": 0.20544666785648613
    },
    "statsFraction": {
      "lo": -0.3740492307692308,
      "hi": 0.21671086350974933,
      "minimax": 0.29538004713949007,
      "bestCommonShift": -0.07866918362974074,
      "rmse": 0.1974529401326813
    },
    "boundaryOrder": true
  },
  {
    "model": "trueLongitude",
    "closureResidual": 0.009999999999999787,
    "rmse": 2.447416276110672,
    "negativeWidths": [
      {
        "name": "觜",
        "w": -1.26
      }
    ],
    "rows": [
      {
        "branch": "卯",
        "host": "氐",
        "u": 1.1452,
        "native": 23.5752,
        "fixedOffsetShift": -0.8699999999999999,
        "fractionShift": -0.750591951219512
      },
      {
        "branch": "寅",
        "host": "尾",
        "u": 3.0115,
        "native": 53.591499999999996,
        "fixedOffsetShift": 2.5,
        "fractionShift": 2.0604384401114206
      },
      {
        "branch": "丑",
        "host": "斗",
        "u": 3.7685,
        "native": 81.88850000000001,
        "fixedOffsetShift": -0.6800000000000002,
        "fractionShift": -0.5595749893481041
      },
      {
        "branch": "子",
        "host": "女",
        "u": 2.0638,
        "native": 110.55380000000001,
        "fixedOffsetShift": 0.9699999999999999,
        "fractionShift": 1.105483273381295
      },
      {
        "branch": "亥",
        "host": "危",
        "u": 12.6491,
        "native": 141.2666,
        "fixedOffsetShift": 2.8,
        "fractionShift": 6.3607811285266465
      },
      {
        "branch": "戌",
        "host": "奎",
        "u": 1.7363,
        "native": 173.9638,
        "fixedOffsetShift": 7.15,
        "fractionShift": 6.728313262451036
      },
      {
        "branch": "酉",
        "host": "胃",
        "u": 3.7456,
        "native": 206.20309999999998,
        "fixedOffsetShift": 3.6200000000000006,
        "fractionShift": 2.8713538266919674
      },
      {
        "branch": "申",
        "host": "毕",
        "u": 6.8805,
        "native": 236.228,
        "fixedOffsetShift": -1.4599999999999995,
        "fractionShift": -1.9270399999999994
      },
      {
        "branch": "未",
        "host": "井",
        "u": 8.3494,
        "native": 264.5269,
        "fixedOffsetShift": -1.0499999999999998,
        "fractionShift": -1.0876705124073476
      },
      {
        "branch": "午",
        "host": "柳",
        "u": 3.868,
        "native": 293.1855,
        "fixedOffsetShift": 1.3599999999999999,
        "fractionShift": 2.6185876923076923
      },
      {
        "branch": "巳",
        "host": "张",
        "u": 15.2606,
        "native": 323.8881,
        "fixedOffsetShift": 7.8100000000000005,
        "fractionShift": 8.307535019673974
      },
      {
        "branch": "辰",
        "host": "轸",
        "u": 10.0797,
        "native": 356.5872,
        "fixedOffsetShift": 5.5,
        "fractionShift": 2.5486638399999997
      }
    ],
    "statsFixed": {
      "lo": -1.4599999999999995,
      "hi": 7.8100000000000005,
      "minimax": 4.635,
      "bestCommonShift": 3.1750000000000007,
      "rmse": 3.8384773456845274
    },
    "statsFraction": {
      "lo": -1.9270399999999994,
      "hi": 8.307535019673974,
      "minimax": 5.117287509836987,
      "bestCommonShift": 3.190247509836987,
      "rmse": 3.9537193278376783
    },
    "boundaryOrder": true
  }
]
角首对齐人为约定；共同零点未知，minimax下界避免误判全局平移为局部形变。投影模型保持分数.295380、保持绝对度.315；真黄经对应5.117288/4.635古度。不能把8.3075古度的条件位移当实测过宫延迟或直接替换命盘。负觜对两模型均可出现（元），真黄经唐也出现；保留宿序反例，不以总周长闭合替代局部有效性。下一轮研究原生12次界是否按赤道等宽再投影，还是另有四正/岁差合同，避免将本轮两种人为宿内地址运输当原术。
