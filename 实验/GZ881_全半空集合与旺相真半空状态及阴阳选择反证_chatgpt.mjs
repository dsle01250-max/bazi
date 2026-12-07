// GZ881 frozen GZ766 and GZ880 inputs, independent research.
const input={
  "xun": [
    {
      "j": 0,
      "start": "子",
      "used": "子丑寅卯辰巳午未申酉",
      "lonely": "戌亥",
      "void": "辰巳",
      "center": "辰巳",
      "branchDeLonely": "卯辰",
      "branchDeVoid": "酉戌",
      "centerSet": [
        4,
        5
      ],
      "lonelySet": [
        10,
        11
      ],
      "elementSet": [
        "土",
        "水"
      ]
    },
    {
      "j": 1,
      "start": "戌",
      "used": "戌亥子丑寅卯辰巳午未",
      "lonely": "申酉",
      "void": "寅卯",
      "center": "寅卯",
      "branchDeLonely": "丑寅",
      "branchDeVoid": "未申",
      "centerSet": [
        2,
        3
      ],
      "lonelySet": [
        8,
        9
      ],
      "elementSet": [
        "金"
      ]
    },
    {
      "j": 2,
      "start": "申",
      "used": "申酉戌亥子丑寅卯辰巳",
      "lonely": "午未",
      "void": "子丑",
      "center": "子丑",
      "branchDeLonely": "亥子",
      "branchDeVoid": "巳午",
      "centerSet": [
        0,
        1
      ],
      "lonelySet": [
        6,
        7
      ],
      "elementSet": [
        "火",
        "土"
      ]
    },
    {
      "j": 3,
      "start": "午",
      "used": "午未申酉戌亥子丑寅卯",
      "lonely": "辰巳",
      "void": "戌亥",
      "center": "戌亥",
      "branchDeLonely": "酉戌",
      "branchDeVoid": "卯辰",
      "centerSet": [
        10,
        11
      ],
      "lonelySet": [
        4,
        5
      ],
      "elementSet": [
        "土",
        "火"
      ]
    },
    {
      "j": 4,
      "start": "辰",
      "used": "辰巳午未申酉戌亥子丑",
      "lonely": "寅卯",
      "void": "申酉",
      "center": "申酉",
      "branchDeLonely": "未申",
      "branchDeVoid": "丑寅",
      "centerSet": [
        8,
        9
      ],
      "lonelySet": [
        2,
        3
      ],
      "elementSet": [
        "木"
      ]
    },
    {
      "j": 5,
      "start": "寅",
      "used": "寅卯辰巳午未申酉戌亥",
      "lonely": "子丑",
      "void": "午未",
      "center": "午未",
      "branchDeLonely": "巳午",
      "branchDeVoid": "亥子",
      "centerSet": [
        6,
        7
      ],
      "lonelySet": [
        0,
        1
      ],
      "elementSet": [
        "水",
        "土"
      ]
    }
  ],
  "branch": [
    {
      "b": "子",
      "e": "水"
    },
    {
      "b": "丑",
      "e": "土"
    },
    {
      "b": "寅",
      "e": "木"
    },
    {
      "b": "卯",
      "e": "木"
    },
    {
      "b": "辰",
      "e": "土"
    },
    {
      "b": "巳",
      "e": "火"
    },
    {
      "b": "午",
      "e": "火"
    },
    {
      "b": "未",
      "e": "土"
    },
    {
      "b": "申",
      "e": "金"
    },
    {
      "b": "酉",
      "e": "金"
    },
    {
      "b": "戌",
      "e": "土"
    },
    {
      "b": "亥",
      "e": "水"
    }
  ],
  "rows": [
    {
      "day": "甲子",
      "k": 0,
      "ps": [
        {
          "t": "寅",
          "g": "寅",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "申",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲子",
      "k": 1,
      "ps": [
        {
          "t": "辰",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "辰",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲子",
      "k": 2,
      "ps": [
        {
          "t": "辰",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "辰",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "午",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲子",
      "k": 3,
      "ps": [
        {
          "t": "申",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "申",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "寅",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲子",
      "k": 4,
      "ps": [
        {
          "t": "辰",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "辰",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "水",
      "gp": [
        {
          "t": "申",
          "g": "辰",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "戌亥",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "甲子",
      "k": 5,
      "ps": [
        {
          "t": "子",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "子",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "巳",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲子",
      "k": 6,
      "ps": [
        {
          "t": "寅",
          "g": "申",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "寅",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "申",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲子",
      "k": 7,
      "ps": [
        {
          "t": "寅",
          "g": "未",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "寅",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲子",
      "k": 8,
      "ps": [
        {
          "t": "戌",
          "g": "寅",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "午",
          "g": "戌",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "寅",
          "g": "午",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "火",
      "gp": [
        {
          "t": "寅",
          "g": "午",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "戌",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "戌",
          "g": "寅",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "voids": "戌亥",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "甲子",
      "k": 9,
      "ps": [
        {
          "t": "午",
          "g": "酉",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "午",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲子",
      "k": 10,
      "ps": [
        {
          "t": "戌",
          "g": "子",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "申",
          "g": "戌",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "午",
          "g": "申",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲子",
      "k": 11,
      "ps": [
        {
          "t": "子",
          "g": "丑",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "子",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "戌",
          "g": "亥",
          "e": "土",
          "sky": true,
          "earth": true,
          "mask": 3
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲寅",
      "k": 0,
      "ps": [
        {
          "t": "寅",
          "g": "寅",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "申",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲寅",
      "k": 1,
      "ps": [
        {
          "t": "辰",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "辰",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲寅",
      "k": 2,
      "ps": [
        {
          "t": "辰",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "辰",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "午",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲寅",
      "k": 3,
      "ps": [
        {
          "t": "申",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲寅",
      "k": 4,
      "ps": [
        {
          "t": "申",
          "g": "辰",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "寅",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "寅",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲寅",
      "k": 5,
      "ps": [
        {
          "t": "子",
          "g": "未",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "巳",
          "g": "子",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "戌",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲寅",
      "k": 6,
      "ps": [
        {
          "t": "寅",
          "g": "申",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "寅",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "申",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲寅",
      "k": 7,
      "ps": [
        {
          "t": "酉",
          "g": "寅",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "辰",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲寅",
      "k": 8,
      "ps": [
        {
          "t": "戌",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "戌",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "午",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "火",
      "gp": [
        {
          "t": "寅",
          "g": "午",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "戌",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "子丑",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "甲寅",
      "k": 9,
      "ps": [
        {
          "t": "丑",
          "g": "辰",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "亥",
          "g": "寅",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "寅",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲寅",
      "k": 10,
      "ps": [
        {
          "t": "戌",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "申",
          "g": "戌",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "申",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲寅",
      "k": 11,
      "ps": [
        {
          "t": "子",
          "g": "丑",
          "e": "水",
          "sky": true,
          "earth": true,
          "mask": 3
        },
        {
          "t": "亥",
          "g": "子",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "戌",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲辰",
      "k": 0,
      "ps": [
        {
          "t": "寅",
          "g": "寅",
          "e": "木",
          "sky": true,
          "earth": true,
          "mask": 3
        },
        {
          "t": "巳",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "申",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲辰",
      "k": 1,
      "ps": [
        {
          "t": "辰",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "巳",
          "g": "辰",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲辰",
      "k": 2,
      "ps": [
        {
          "t": "辰",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "午",
          "g": "辰",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "午",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲辰",
      "k": 3,
      "ps": [
        {
          "t": "申",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "亥",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲辰",
      "k": 4,
      "ps": [
        {
          "t": "申",
          "g": "辰",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "水",
      "gp": [
        {
          "t": "申",
          "g": "辰",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "寅卯",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "甲辰",
      "k": 5,
      "ps": [
        {
          "t": "寅",
          "g": "酉",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "未",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "子",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲辰",
      "k": 6,
      "ps": [
        {
          "t": "寅",
          "g": "申",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "申",
          "g": "寅",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "寅",
          "g": "申",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲辰",
      "k": 7,
      "ps": [
        {
          "t": "午",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "午",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "丑",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲辰",
      "k": 8,
      "ps": [
        {
          "t": "子",
          "g": "辰",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "子",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "水",
      "gp": [
        {
          "t": "申",
          "g": "子",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "辰",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "寅卯",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "甲辰",
      "k": 9,
      "ps": [
        {
          "t": "申",
          "g": "亥",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "申",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "巳",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲辰",
      "k": 10,
      "ps": [
        {
          "t": "寅",
          "g": "辰",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "子",
          "g": "寅",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "戌",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲辰",
      "k": 11,
      "ps": [
        {
          "t": "子",
          "g": "丑",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "子",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲午",
      "k": 0,
      "ps": [
        {
          "t": "寅",
          "g": "寅",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "巳",
          "e": "火",
          "sky": true,
          "earth": true,
          "mask": 3
        },
        {
          "t": "申",
          "g": "申",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲午",
      "k": 1,
      "ps": [
        {
          "t": "辰",
          "g": "卯",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "巳",
          "g": "辰",
          "e": "火",
          "sky": true,
          "earth": true,
          "mask": 3
        },
        {
          "t": "午",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲午",
      "k": 2,
      "ps": [
        {
          "t": "辰",
          "g": "寅",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "午",
          "g": "辰",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "申",
          "g": "午",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲午",
      "k": 3,
      "ps": [
        {
          "t": "申",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "亥",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲午",
      "k": 4,
      "ps": [
        {
          "t": "寅",
          "g": "戌",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "寅",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "午",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "火",
      "gp": [
        {
          "t": "寅",
          "g": "戌",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "寅",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "午",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "辰巳",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "甲午",
      "k": 5,
      "ps": [
        {
          "t": "子",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "子",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "戌",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲午",
      "k": 6,
      "ps": [
        {
          "t": "寅",
          "g": "申",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "寅",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "申",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲午",
      "k": 7,
      "ps": [
        {
          "t": "酉",
          "g": "寅",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "酉",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "亥",
          "g": "辰",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲午",
      "k": 8,
      "ps": [
        {
          "t": "戌",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "戌",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "午",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "火",
      "gp": [
        {
          "t": "寅",
          "g": "午",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "戌",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "辰巳",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "甲午",
      "k": 9,
      "ps": [
        {
          "t": "申",
          "g": "亥",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "申",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "寅",
          "g": "巳",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲午",
      "k": 10,
      "ps": [
        {
          "t": "寅",
          "g": "辰",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "子",
          "g": "寅",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲午",
      "k": 11,
      "ps": [
        {
          "t": "子",
          "g": "丑",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "子",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲申",
      "k": 0,
      "ps": [
        {
          "t": "寅",
          "g": "寅",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "申",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲申",
      "k": 1,
      "ps": [
        {
          "t": "辰",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "辰",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "巳",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲申",
      "k": 2,
      "ps": [
        {
          "t": "辰",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "辰",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "申",
          "g": "午",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲申",
      "k": 3,
      "ps": [
        {
          "t": "申",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲申",
      "k": 4,
      "ps": [
        {
          "t": "辰",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "辰",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "水",
      "gp": [
        {
          "t": "申",
          "g": "辰",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "午未",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "甲申",
      "k": 5,
      "ps": [
        {
          "t": "子",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "巳",
          "g": "子",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲申",
      "k": 6,
      "ps": [
        {
          "t": "寅",
          "g": "申",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "寅",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "申",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲申",
      "k": 7,
      "ps": [
        {
          "t": "戌",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "戌",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "巳",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲申",
      "k": 8,
      "ps": [
        {
          "t": "子",
          "g": "辰",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "子",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "水",
      "gp": [
        {
          "t": "申",
          "g": "子",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "辰",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "午未",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "甲申",
      "k": 9,
      "ps": [
        {
          "t": "巳",
          "g": "申",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "巳",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "寅",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲申",
      "k": 10,
      "ps": [
        {
          "t": "午",
          "g": "申",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "辰",
          "g": "午",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "寅",
          "g": "辰",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲申",
      "k": 11,
      "ps": [
        {
          "t": "子",
          "g": "丑",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "子",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲戌",
      "k": 0,
      "ps": [
        {
          "t": "寅",
          "g": "寅",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "申",
          "e": "金",
          "sky": true,
          "earth": true,
          "mask": 3
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲戌",
      "k": 1,
      "ps": [
        {
          "t": "辰",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "辰",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲戌",
      "k": 2,
      "ps": [
        {
          "t": "辰",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "辰",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "午",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": "水",
      "gp": [
        {
          "t": "申",
          "g": "午",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "子",
          "g": "戌",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "申酉",
      "gSky": 2,
      "gBoth": 2
    },
    {
      "day": "甲戌",
      "k": 3,
      "ps": [
        {
          "t": "申",
          "g": "巳",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "亥",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "寅",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲戌",
      "k": 4,
      "ps": [
        {
          "t": "寅",
          "g": "戌",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "寅",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "午",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "火",
      "gp": [
        {
          "t": "寅",
          "g": "戌",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "寅",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "午",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "申酉",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "甲戌",
      "k": 5,
      "ps": [
        {
          "t": "子",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "子",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲戌",
      "k": 6,
      "ps": [
        {
          "t": "寅",
          "g": "申",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "申",
          "g": "寅",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "寅",
          "g": "申",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲戌",
      "k": 7,
      "ps": [
        {
          "t": "子",
          "g": "巳",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "未",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲戌",
      "k": 8,
      "ps": [
        {
          "t": "戌",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "戌",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "午",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "火",
      "gp": [
        {
          "t": "寅",
          "g": "午",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "戌",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "申酉",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "甲戌",
      "k": 9,
      "ps": [
        {
          "t": "申",
          "g": "亥",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "巳",
          "g": "申",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "寅",
          "g": "巳",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲戌",
      "k": 10,
      "ps": [
        {
          "t": "午",
          "g": "申",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "辰",
          "g": "午",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "辰",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "甲戌",
      "k": 11,
      "ps": [
        {
          "t": "子",
          "g": "丑",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "子",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙丑",
      "k": 0,
      "ps": [
        {
          "t": "辰",
          "g": "辰",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "丑",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "戌",
          "e": "土",
          "sky": true,
          "earth": true,
          "mask": 3
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙丑",
      "k": 1,
      "ps": [
        {
          "t": "寅",
          "g": "丑",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "寅",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙丑",
      "k": 2,
      "ps": [
        {
          "t": "申",
          "g": "午",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "申",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "子",
          "g": "戌",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙丑",
      "k": 3,
      "ps": [
        {
          "t": "未",
          "g": "辰",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "未",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "丑",
          "g": "戌",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙丑",
      "k": 4,
      "ps": [
        {
          "t": "酉",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "丑",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "金",
      "gp": [
        {
          "t": "巳",
          "g": "丑",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "戌亥",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "乙丑",
      "k": 5,
      "ps": [
        {
          "t": "寅",
          "g": "酉",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙丑",
      "k": 6,
      "ps": [
        {
          "t": "戌",
          "g": "辰",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "辰",
          "g": "戌",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "戌",
          "g": "辰",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙丑",
      "k": 7,
      "ps": [
        {
          "t": "卯",
          "g": "申",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "卯",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "巳",
          "g": "戌",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙丑",
      "k": 8,
      "ps": [
        {
          "t": "巳",
          "g": "酉",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "丑",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "金",
      "gp": [
        {
          "t": "巳",
          "g": "酉",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "丑",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "戌亥",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "乙丑",
      "k": 9,
      "ps": [
        {
          "t": "丑",
          "g": "辰",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "丑",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "未",
          "g": "戌",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙丑",
      "k": 10,
      "ps": [
        {
          "t": "亥",
          "g": "丑",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "酉",
          "g": "亥",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "未",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙丑",
      "k": 11,
      "ps": [
        {
          "t": "子",
          "g": "丑",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "子",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "戌",
          "g": "亥",
          "e": "土",
          "sky": true,
          "earth": true,
          "mask": 3
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙卯",
      "k": 0,
      "ps": [
        {
          "t": "辰",
          "g": "辰",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "卯",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "子",
          "e": "水",
          "sky": true,
          "earth": true,
          "mask": 3
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙卯",
      "k": 1,
      "ps": [
        {
          "t": "辰",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "辰",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙卯",
      "k": 2,
      "ps": [
        {
          "t": "申",
          "g": "午",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "戌",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙卯",
      "k": 3,
      "ps": [
        {
          "t": "酉",
          "g": "午",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "酉",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "卯",
          "g": "子",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙卯",
      "k": 4,
      "ps": [
        {
          "t": "未",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "子丑",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "乙卯",
      "k": 5,
      "ps": [
        {
          "t": "寅",
          "g": "酉",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "未",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙卯",
      "k": 6,
      "ps": [
        {
          "t": "卯",
          "g": "酉",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "卯",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "酉",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙卯",
      "k": 7,
      "ps": [
        {
          "t": "午",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "午",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "申",
          "g": "丑",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙卯",
      "k": 8,
      "ps": [
        {
          "t": "未",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "未",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "未",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "子丑",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "乙卯",
      "k": 9,
      "ps": [
        {
          "t": "丑",
          "g": "辰",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "戌",
          "g": "丑",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "未",
          "g": "戌",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙卯",
      "k": 10,
      "ps": [
        {
          "t": "亥",
          "g": "丑",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "酉",
          "g": "亥",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙卯",
      "k": 11,
      "ps": [
        {
          "t": "丑",
          "g": "寅",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "子",
          "g": "丑",
          "e": "水",
          "sky": true,
          "earth": true,
          "mask": 3
        },
        {
          "t": "亥",
          "g": "子",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙巳",
      "k": 0,
      "ps": [
        {
          "t": "辰",
          "g": "辰",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "申",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙巳",
      "k": 1,
      "ps": [
        {
          "t": "未",
          "g": "午",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "未",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "申",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙巳",
      "k": 2,
      "ps": [
        {
          "t": "申",
          "g": "午",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "戌",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙巳",
      "k": 3,
      "ps": [
        {
          "t": "未",
          "g": "辰",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "戌",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙巳",
      "k": 4,
      "ps": [
        {
          "t": "酉",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "丑",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "金",
      "gp": [
        {
          "t": "巳",
          "g": "丑",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "寅卯",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "乙巳",
      "k": 5,
      "ps": [
        {
          "t": "寅",
          "g": "酉",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "未",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "子",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙巳",
      "k": 6,
      "ps": [
        {
          "t": "巳",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "巳",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙巳",
      "k": 7,
      "ps": [
        {
          "t": "午",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "午",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "丑",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙巳",
      "k": 8,
      "ps": [
        {
          "t": "酉",
          "g": "丑",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "酉",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "金",
      "gp": [
        {
          "t": "巳",
          "g": "酉",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "丑",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "寅卯",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "乙巳",
      "k": 9,
      "ps": [
        {
          "t": "丑",
          "g": "辰",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "丑",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "戌",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙巳",
      "k": 10,
      "ps": [
        {
          "t": "丑",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "亥",
          "g": "丑",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "亥",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙巳",
      "k": 11,
      "ps": [
        {
          "t": "卯",
          "g": "辰",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "寅",
          "g": "卯",
          "e": "木",
          "sky": true,
          "earth": true,
          "mask": 3
        },
        {
          "t": "丑",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙未",
      "k": 0,
      "ps": [
        {
          "t": "辰",
          "g": "辰",
          "e": "土",
          "sky": true,
          "earth": true,
          "mask": 3
        },
        {
          "t": "未",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "丑",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙未",
      "k": 1,
      "ps": [
        {
          "t": "酉",
          "g": "申",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "戌",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙未",
      "k": 2,
      "ps": [
        {
          "t": "申",
          "g": "午",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "戌",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙未",
      "k": 3,
      "ps": [
        {
          "t": "未",
          "g": "辰",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "戌",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "戌",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙未",
      "k": 4,
      "ps": [
        {
          "t": "亥",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "辰巳",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "乙未",
      "k": 5,
      "ps": [
        {
          "t": "巳",
          "g": "子",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "戌",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "卯",
          "g": "戌",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙未",
      "k": 6,
      "ps": [
        {
          "t": "戌",
          "g": "辰",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "辰",
          "g": "戌",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "戌",
          "g": "辰",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙未",
      "k": 7,
      "ps": [
        {
          "t": "午",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "午",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "丑",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙未",
      "k": 8,
      "ps": [
        {
          "t": "卯",
          "g": "未",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "未",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "辰巳",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "乙未",
      "k": 9,
      "ps": [
        {
          "t": "丑",
          "g": "辰",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "戌",
          "g": "丑",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "戌",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙未",
      "k": 10,
      "ps": [
        {
          "t": "亥",
          "g": "丑",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "辰",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "巳",
          "g": "未",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙未",
      "k": 11,
      "ps": [
        {
          "t": "戌",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "辰",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "午",
          "g": "未",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙酉",
      "k": 0,
      "ps": [
        {
          "t": "辰",
          "g": "辰",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "酉",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "卯",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙酉",
      "k": 1,
      "ps": [
        {
          "t": "亥",
          "g": "戌",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "亥",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙酉",
      "k": 2,
      "ps": [
        {
          "t": "申",
          "g": "午",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "戌",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "戌",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙酉",
      "k": 3,
      "ps": [
        {
          "t": "未",
          "g": "辰",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "戌",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "丑",
          "g": "戌",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙酉",
      "k": 4,
      "ps": [
        {
          "t": "申",
          "g": "辰",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "水",
      "gp": [
        {
          "t": "申",
          "g": "辰",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "午未",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "乙酉",
      "k": 5,
      "ps": [
        {
          "t": "未",
          "g": "寅",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "子",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "巳",
          "g": "子",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙酉",
      "k": 6,
      "ps": [
        {
          "t": "卯",
          "g": "酉",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "卯",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "酉",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙酉",
      "k": 7,
      "ps": [
        {
          "t": "亥",
          "g": "辰",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "亥",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "丑",
          "g": "午",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙酉",
      "k": 8,
      "ps": [
        {
          "t": "巳",
          "g": "酉",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "丑",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "金",
      "gp": [
        {
          "t": "巳",
          "g": "酉",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "丑",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "午未",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "乙酉",
      "k": 9,
      "ps": [
        {
          "t": "丑",
          "g": "辰",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "丑",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "戌",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙酉",
      "k": 10,
      "ps": [
        {
          "t": "未",
          "g": "酉",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "巳",
          "g": "未",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "卯",
          "g": "巳",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙酉",
      "k": 11,
      "ps": [
        {
          "t": "申",
          "g": "酉",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "申",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "午",
          "g": "未",
          "e": "火",
          "sky": true,
          "earth": true,
          "mask": 3
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙亥",
      "k": 0,
      "ps": [
        {
          "t": "辰",
          "g": "辰",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "亥",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙亥",
      "k": 1,
      "ps": [
        {
          "t": "丑",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "丑",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "寅",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙亥",
      "k": 2,
      "ps": [
        {
          "t": "申",
          "g": "午",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "戌",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "子",
          "g": "戌",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙亥",
      "k": 3,
      "ps": [
        {
          "t": "未",
          "g": "辰",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "戌",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙亥",
      "k": 4,
      "ps": [
        {
          "t": "未",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "申酉",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "乙亥",
      "k": 5,
      "ps": [
        {
          "t": "寅",
          "g": "酉",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "未",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙亥",
      "k": 6,
      "ps": [
        {
          "t": "巳",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "巳",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙亥",
      "k": 7,
      "ps": [
        {
          "t": "午",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "午",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "丑",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙亥",
      "k": 8,
      "ps": [
        {
          "t": "未",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "未",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "未",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "申酉",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "乙亥",
      "k": 9,
      "ps": [
        {
          "t": "丑",
          "g": "辰",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "丑",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "戌",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙亥",
      "k": 10,
      "ps": [
        {
          "t": "酉",
          "g": "亥",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "未",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "巳",
          "g": "未",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "乙亥",
      "k": 11,
      "ps": [
        {
          "t": "戌",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "戌",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "申",
          "g": "酉",
          "e": "金",
          "sky": true,
          "earth": true,
          "mask": 3
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙子",
      "k": 0,
      "ps": [
        {
          "t": "巳",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "申",
          "e": "金",
          "sky": true,
          "earth": true,
          "mask": 3
        },
        {
          "t": "寅",
          "g": "寅",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙子",
      "k": 1,
      "ps": [
        {
          "t": "寅",
          "g": "丑",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "寅",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙子",
      "k": 2,
      "ps": [
        {
          "t": "辰",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "辰",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "午",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙子",
      "k": 3,
      "ps": [
        {
          "t": "申",
          "g": "巳",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "亥",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "寅",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙子",
      "k": 4,
      "ps": [
        {
          "t": "酉",
          "g": "巳",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "丑",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "巳",
          "g": "丑",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "金",
      "gp": [
        {
          "t": "巳",
          "g": "丑",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "巳",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "丑",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "voids": "申酉",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "丙子",
      "k": 5,
      "ps": [
        {
          "t": "巳",
          "g": "子",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "戌",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙子",
      "k": 6,
      "ps": [
        {
          "t": "午",
          "g": "子",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "午",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "子",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙子",
      "k": 7,
      "ps": [
        {
          "t": "子",
          "g": "巳",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "未",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙子",
      "k": 8,
      "ps": [
        {
          "t": "申",
          "g": "子",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "辰",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "子",
          "g": "辰",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "水",
      "gp": [
        {
          "t": "申",
          "g": "子",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "子",
          "g": "辰",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "voids": "申酉",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "丙子",
      "k": 9,
      "ps": [
        {
          "t": "午",
          "g": "酉",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "卯",
          "g": "午",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙子",
      "k": 10,
      "ps": [
        {
          "t": "丑",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "丑",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "亥",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙子",
      "k": 11,
      "ps": [
        {
          "t": "戌",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "戌",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "申",
          "g": "酉",
          "e": "金",
          "sky": true,
          "earth": true,
          "mask": 3
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙寅",
      "k": 0,
      "ps": [
        {
          "t": "巳",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "申",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "寅",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙寅",
      "k": 1,
      "ps": [
        {
          "t": "辰",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "辰",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙寅",
      "k": 2,
      "ps": [
        {
          "t": "辰",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "辰",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "午",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙寅",
      "k": 3,
      "ps": [
        {
          "t": "申",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "申",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "寅",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙寅",
      "k": 4,
      "ps": [
        {
          "t": "酉",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "丑",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "金",
      "gp": [
        {
          "t": "巳",
          "g": "丑",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "戌亥",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "丙寅",
      "k": 5,
      "ps": [
        {
          "t": "子",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "子",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "巳",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙寅",
      "k": 6,
      "ps": [
        {
          "t": "寅",
          "g": "申",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "寅",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "申",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙寅",
      "k": 7,
      "ps": [
        {
          "t": "子",
          "g": "巳",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "未",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙寅",
      "k": 8,
      "ps": [
        {
          "t": "戌",
          "g": "寅",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "午",
          "g": "戌",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "寅",
          "g": "午",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "火",
      "gp": [
        {
          "t": "寅",
          "g": "午",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "戌",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "戌",
          "g": "寅",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "voids": "戌亥",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "丙寅",
      "k": 9,
      "ps": [
        {
          "t": "亥",
          "g": "寅",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "申",
          "g": "亥",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "巳",
          "g": "申",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙寅",
      "k": 10,
      "ps": [
        {
          "t": "丑",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "丑",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "酉",
          "g": "亥",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙寅",
      "k": 11,
      "ps": [
        {
          "t": "子",
          "g": "丑",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "子",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "戌",
          "g": "亥",
          "e": "土",
          "sky": true,
          "earth": true,
          "mask": 3
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙辰",
      "k": 0,
      "ps": [
        {
          "t": "巳",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "申",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "寅",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙辰",
      "k": 1,
      "ps": [
        {
          "t": "亥",
          "g": "戌",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙辰",
      "k": 2,
      "ps": [
        {
          "t": "申",
          "g": "午",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "戌",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙辰",
      "k": 3,
      "ps": [
        {
          "t": "申",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙辰",
      "k": 4,
      "ps": [
        {
          "t": "酉",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "酉",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "巳",
          "g": "丑",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": "金",
      "gp": [
        {
          "t": "巳",
          "g": "丑",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "酉",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "酉",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "voids": "子丑",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "丙辰",
      "k": 5,
      "ps": [
        {
          "t": "寅",
          "g": "酉",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "未",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙辰",
      "k": 6,
      "ps": [
        {
          "t": "巳",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "巳",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙辰",
      "k": 7,
      "ps": [
        {
          "t": "午",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "午",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "申",
          "g": "丑",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙辰",
      "k": 8,
      "ps": [
        {
          "t": "子",
          "g": "辰",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "申",
          "g": "子",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "辰",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "水",
      "gp": [
        {
          "t": "申",
          "g": "子",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "子",
          "g": "辰",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "辰",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "子丑",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "丙辰",
      "k": 9,
      "ps": [
        {
          "t": "亥",
          "g": "寅",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "亥",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "申",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙辰",
      "k": 10,
      "ps": [
        {
          "t": "丑",
          "g": "卯",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "亥",
          "g": "丑",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "酉",
          "g": "亥",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙辰",
      "k": 11,
      "ps": [
        {
          "t": "卯",
          "g": "辰",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "卯",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "寅",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙午",
      "k": 0,
      "ps": [
        {
          "t": "巳",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "申",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "寅",
          "e": "木",
          "sky": true,
          "earth": true,
          "mask": 3
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙午",
      "k": 1,
      "ps": [
        {
          "t": "申",
          "g": "未",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "申",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙午",
      "k": 2,
      "ps": [
        {
          "t": "申",
          "g": "午",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "戌",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙午",
      "k": 3,
      "ps": [
        {
          "t": "申",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "亥",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙午",
      "k": 4,
      "ps": [
        {
          "t": "酉",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "丑",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "金",
      "gp": [
        {
          "t": "巳",
          "g": "丑",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "寅卯",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "丙午",
      "k": 5,
      "ps": [
        {
          "t": "辰",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "辰",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "酉",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙午",
      "k": 6,
      "ps": [
        {
          "t": "午",
          "g": "子",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "午",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "子",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙午",
      "k": 7,
      "ps": [
        {
          "t": "子",
          "g": "巳",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "未",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙午",
      "k": 8,
      "ps": [
        {
          "t": "戌",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "午",
          "g": "戌",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "午",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": "火",
      "gp": [
        {
          "t": "寅",
          "g": "午",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "午",
          "g": "戌",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "voids": "寅卯",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "丙午",
      "k": 9,
      "ps": [
        {
          "t": "子",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "酉",
          "g": "子",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "酉",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙午",
      "k": 10,
      "ps": [
        {
          "t": "丑",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "亥",
          "g": "丑",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "亥",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙午",
      "k": 11,
      "ps": [
        {
          "t": "卯",
          "g": "辰",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "寅",
          "g": "卯",
          "e": "木",
          "sky": true,
          "earth": true,
          "mask": 3
        },
        {
          "t": "丑",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙申",
      "k": 0,
      "ps": [
        {
          "t": "巳",
          "g": "巳",
          "e": "火",
          "sky": true,
          "earth": true,
          "mask": 3
        },
        {
          "t": "申",
          "g": "申",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "寅",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙申",
      "k": 1,
      "ps": [
        {
          "t": "酉",
          "g": "申",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "戌",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙申",
      "k": 2,
      "ps": [
        {
          "t": "子",
          "g": "戌",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "子",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "寅",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙申",
      "k": 3,
      "ps": [
        {
          "t": "申",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "亥",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙申",
      "k": 4,
      "ps": [
        {
          "t": "酉",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "丑",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "丑",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": "金",
      "gp": [
        {
          "t": "巳",
          "g": "丑",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "酉",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "丑",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "辰巳",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "丙申",
      "k": 5,
      "ps": [
        {
          "t": "卯",
          "g": "戌",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "卯",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙申",
      "k": 6,
      "ps": [
        {
          "t": "寅",
          "g": "申",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "寅",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "申",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙申",
      "k": 7,
      "ps": [
        {
          "t": "戌",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "戌",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "子",
          "g": "巳",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙申",
      "k": 8,
      "ps": [
        {
          "t": "子",
          "g": "辰",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "申",
          "g": "子",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "申",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": "水",
      "gp": [
        {
          "t": "申",
          "g": "子",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "辰",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "辰",
          "g": "申",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "voids": "辰巳",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "丙申",
      "k": 9,
      "ps": [
        {
          "t": "巳",
          "g": "申",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "寅",
          "g": "巳",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "亥",
          "g": "寅",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙申",
      "k": 10,
      "ps": [
        {
          "t": "丑",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "丑",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "亥",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙申",
      "k": 11,
      "ps": [
        {
          "t": "卯",
          "g": "辰",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "寅",
          "g": "卯",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙戌",
      "k": 0,
      "ps": [
        {
          "t": "巳",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "申",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "寅",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙戌",
      "k": 1,
      "ps": [
        {
          "t": "亥",
          "g": "戌",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "亥",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙戌",
      "k": 2,
      "ps": [
        {
          "t": "子",
          "g": "戌",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "子",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙戌",
      "k": 3,
      "ps": [
        {
          "t": "申",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙戌",
      "k": 4,
      "ps": [
        {
          "t": "酉",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "丑",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "金",
      "gp": [
        {
          "t": "巳",
          "g": "丑",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "午未",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "丙戌",
      "k": 5,
      "ps": [
        {
          "t": "申",
          "g": "卯",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "丑",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙戌",
      "k": 6,
      "ps": [
        {
          "t": "巳",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "巳",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙戌",
      "k": 7,
      "ps": [
        {
          "t": "子",
          "g": "巳",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "子",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "寅",
          "g": "未",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙戌",
      "k": 8,
      "ps": [
        {
          "t": "酉",
          "g": "丑",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "酉",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "金",
      "gp": [
        {
          "t": "巳",
          "g": "酉",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "丑",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "午未",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "丙戌",
      "k": 9,
      "ps": [
        {
          "t": "亥",
          "g": "寅",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "亥",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "申",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙戌",
      "k": 10,
      "ps": [
        {
          "t": "丑",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "丑",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "亥",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丙戌",
      "k": 11,
      "ps": [
        {
          "t": "卯",
          "g": "辰",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "卯",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁丑",
      "k": 0,
      "ps": [
        {
          "t": "丑",
          "g": "丑",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "戌",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁丑",
      "k": 1,
      "ps": [
        {
          "t": "申",
          "g": "未",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "酉",
          "g": "申",
          "e": "金",
          "sky": true,
          "earth": true,
          "mask": 3
        },
        {
          "t": "戌",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁丑",
      "k": 2,
      "ps": [
        {
          "t": "酉",
          "g": "未",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "亥",
          "g": "酉",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "丑",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁丑",
      "k": 3,
      "ps": [
        {
          "t": "午",
          "g": "卯",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "丑",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁丑",
      "k": 4,
      "ps": [
        {
          "t": "酉",
          "g": "巳",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "丑",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "巳",
          "g": "丑",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "金",
      "gp": [
        {
          "t": "巳",
          "g": "丑",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "巳",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "丑",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "voids": "申酉",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "丁丑",
      "k": 5,
      "ps": [
        {
          "t": "巳",
          "g": "子",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "戌",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁丑",
      "k": 6,
      "ps": [
        {
          "t": "亥",
          "g": "巳",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "丑",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁丑",
      "k": 7,
      "ps": [
        {
          "t": "卯",
          "g": "申",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "戌",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "戌",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁丑",
      "k": 8,
      "ps": [
        {
          "t": "巳",
          "g": "酉",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "丑",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "丑",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": "金",
      "gp": [
        {
          "t": "巳",
          "g": "酉",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "酉",
          "g": "丑",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "丑",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "申酉",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "丁丑",
      "k": 9,
      "ps": [
        {
          "t": "子",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "丑",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁丑",
      "k": 10,
      "ps": [
        {
          "t": "亥",
          "g": "丑",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "亥",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "未",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁丑",
      "k": 11,
      "ps": [
        {
          "t": "子",
          "g": "丑",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "子",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁卯",
      "k": 0,
      "ps": [
        {
          "t": "卯",
          "g": "卯",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "子",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "午",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁卯",
      "k": 1,
      "ps": [
        {
          "t": "辰",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "辰",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁卯",
      "k": 2,
      "ps": [
        {
          "t": "酉",
          "g": "未",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "酉",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "丑",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": "金",
      "gp": [
        {
          "t": "巳",
          "g": "卯",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "未",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "voids": "戌亥",
      "gSky": 3,
      "gBoth": 2
    },
    {
      "day": "丁卯",
      "k": 3,
      "ps": [
        {
          "t": "酉",
          "g": "午",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "酉",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "子",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁卯",
      "k": 4,
      "ps": [
        {
          "t": "未",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "未",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "卯",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "未",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "卯",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "未",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "戌亥",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "丁卯",
      "k": 5,
      "ps": [
        {
          "t": "巳",
          "g": "子",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "巳",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "卯",
          "g": "戌",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁卯",
      "k": 6,
      "ps": [
        {
          "t": "卯",
          "g": "酉",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "卯",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "酉",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁卯",
      "k": 7,
      "ps": [
        {
          "t": "戌",
          "g": "卯",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "巳",
          "g": "戌",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "子",
          "g": "巳",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁卯",
      "k": 8,
      "ps": [
        {
          "t": "未",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "卯",
          "g": "未",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "卯",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "卯",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "卯",
          "g": "未",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "voids": "戌亥",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "丁卯",
      "k": 9,
      "ps": [
        {
          "t": "子",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "子",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "酉",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁卯",
      "k": 10,
      "ps": [
        {
          "t": "亥",
          "g": "丑",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "酉",
          "g": "亥",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "未",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁卯",
      "k": 11,
      "ps": [
        {
          "t": "丑",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "丑",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "子",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁巳",
      "k": 0,
      "ps": [
        {
          "t": "巳",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "申",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "寅",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁巳",
      "k": 1,
      "ps": [
        {
          "t": "申",
          "g": "未",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "申",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁巳",
      "k": 2,
      "ps": [
        {
          "t": "酉",
          "g": "未",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "酉",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "亥",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁巳",
      "k": 3,
      "ps": [
        {
          "t": "申",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁巳",
      "k": 4,
      "ps": [
        {
          "t": "酉",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "酉",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "巳",
          "g": "丑",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": "金",
      "gp": [
        {
          "t": "巳",
          "g": "丑",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "酉",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "酉",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "voids": "子丑",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "丁巳",
      "k": 5,
      "ps": [
        {
          "t": "巳",
          "g": "子",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "戌",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "戌",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁巳",
      "k": 6,
      "ps": [
        {
          "t": "巳",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "巳",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁巳",
      "k": 7,
      "ps": [
        {
          "t": "酉",
          "g": "寅",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "辰",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁巳",
      "k": 8,
      "ps": [
        {
          "t": "亥",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "未",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "未",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "子丑",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "丁巳",
      "k": 9,
      "ps": [
        {
          "t": "亥",
          "g": "寅",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "亥",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "申",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁巳",
      "k": 10,
      "ps": [
        {
          "t": "丑",
          "g": "卯",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "亥",
          "g": "丑",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "酉",
          "g": "亥",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "金",
      "gp": [
        {
          "t": "巳",
          "g": "未",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "亥",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "卯",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "voids": "子丑",
      "gSky": 2,
      "gBoth": 2
    },
    {
      "day": "丁巳",
      "k": 11,
      "ps": [
        {
          "t": "卯",
          "g": "辰",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "卯",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "寅",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁未",
      "k": 0,
      "ps": [
        {
          "t": "未",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "丑",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "戌",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁未",
      "k": 1,
      "ps": [
        {
          "t": "申",
          "g": "未",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "申",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁未",
      "k": 2,
      "ps": [
        {
          "t": "酉",
          "g": "未",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "酉",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁未",
      "k": 3,
      "ps": [
        {
          "t": "亥",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁未",
      "k": 4,
      "ps": [
        {
          "t": "亥",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "亥",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "未",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "亥",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "未",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "voids": "寅卯",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "丁未",
      "k": 5,
      "ps": [
        {
          "t": "巳",
          "g": "子",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "戌",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁未",
      "k": 6,
      "ps": [
        {
          "t": "巳",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁未",
      "k": 7,
      "ps": [
        {
          "t": "酉",
          "g": "寅",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "辰",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "辰",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁未",
      "k": 8,
      "ps": [
        {
          "t": "卯",
          "g": "未",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "亥",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "未",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "卯",
          "g": "未",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "未",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "寅卯",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "丁未",
      "k": 9,
      "ps": [
        {
          "t": "亥",
          "g": "寅",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "辰",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁未",
      "k": 10,
      "ps": [
        {
          "t": "丑",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "巳",
          "g": "未",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "未",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁未",
      "k": 11,
      "ps": [
        {
          "t": "卯",
          "g": "辰",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "午",
          "g": "未",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "未",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁酉",
      "k": 0,
      "ps": [
        {
          "t": "酉",
          "g": "酉",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "丑",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁酉",
      "k": 1,
      "ps": [
        {
          "t": "亥",
          "g": "戌",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "亥",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁酉",
      "k": 2,
      "ps": [
        {
          "t": "酉",
          "g": "未",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "酉",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁酉",
      "k": 3,
      "ps": [
        {
          "t": "子",
          "g": "酉",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "子",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "卯",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁酉",
      "k": 4,
      "ps": [
        {
          "t": "亥",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "辰巳",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "丁酉",
      "k": 5,
      "ps": [
        {
          "t": "未",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "子",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁酉",
      "k": 6,
      "ps": [
        {
          "t": "卯",
          "g": "酉",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "卯",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "酉",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁酉",
      "k": 7,
      "ps": [
        {
          "t": "亥",
          "g": "辰",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "午",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "午",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁酉",
      "k": 8,
      "ps": [
        {
          "t": "巳",
          "g": "酉",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "丑",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "酉",
          "g": "丑",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "金",
      "gp": [
        {
          "t": "巳",
          "g": "酉",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "酉",
          "g": "丑",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "voids": "辰巳",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "丁酉",
      "k": 9,
      "ps": [
        {
          "t": "午",
          "g": "酉",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "午",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁酉",
      "k": 10,
      "ps": [
        {
          "t": "丑",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "未",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "巳",
          "g": "未",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁酉",
      "k": 11,
      "ps": [
        {
          "t": "申",
          "g": "酉",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "未",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁亥",
      "k": 0,
      "ps": [
        {
          "t": "亥",
          "g": "亥",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "未",
          "e": "土",
          "sky": true,
          "earth": true,
          "mask": 3
        },
        {
          "t": "丑",
          "g": "丑",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁亥",
      "k": 1,
      "ps": [
        {
          "t": "申",
          "g": "未",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "酉",
          "g": "申",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁亥",
      "k": 2,
      "ps": [
        {
          "t": "酉",
          "g": "未",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "亥",
          "g": "酉",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁亥",
      "k": 3,
      "ps": [
        {
          "t": "午",
          "g": "卯",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "戌",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "寅",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "火",
      "gp": [
        {
          "t": "寅",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "卯",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "戌",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "voids": "午未",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "丁亥",
      "k": 4,
      "ps": [
        {
          "t": "未",
          "g": "卯",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "亥",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "卯",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "卯",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "卯",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "voids": "午未",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "丁亥",
      "k": 5,
      "ps": [
        {
          "t": "巳",
          "g": "子",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "戌",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁亥",
      "k": 6,
      "ps": [
        {
          "t": "巳",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "巳",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁亥",
      "k": 7,
      "ps": [
        {
          "t": "午",
          "g": "亥",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "丑",
          "g": "午",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "申",
          "g": "丑",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁亥",
      "k": 8,
      "ps": [
        {
          "t": "未",
          "g": "亥",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "卯",
          "g": "未",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "亥",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "未",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "未",
          "g": "亥",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "voids": "午未",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "丁亥",
      "k": 9,
      "ps": [
        {
          "t": "巳",
          "g": "申",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "巳",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "寅",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁亥",
      "k": 10,
      "ps": [
        {
          "t": "酉",
          "g": "亥",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "酉",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "巳",
          "g": "未",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "丁亥",
      "k": 11,
      "ps": [
        {
          "t": "戌",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "戌",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "酉",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊子",
      "k": 0,
      "ps": [
        {
          "t": "巳",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "申",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "寅",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊子",
      "k": 1,
      "ps": [
        {
          "t": "寅",
          "g": "丑",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "寅",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊子",
      "k": 2,
      "ps": [
        {
          "t": "辰",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "辰",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "申",
          "g": "午",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊子",
      "k": 3,
      "ps": [
        {
          "t": "卯",
          "g": "子",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "卯",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "酉",
          "g": "午",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊子",
      "k": 4,
      "ps": [
        {
          "t": "辰",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "辰",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "水",
      "gp": [
        {
          "t": "申",
          "g": "辰",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "午未",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "戊子",
      "k": 5,
      "ps": [
        {
          "t": "巳",
          "g": "子",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "戌",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊子",
      "k": 6,
      "ps": [
        {
          "t": "午",
          "g": "子",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "子",
          "g": "午",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "午",
          "g": "子",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊子",
      "k": 7,
      "ps": [
        {
          "t": "子",
          "g": "巳",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "子",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "寅",
          "g": "未",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊子",
      "k": 8,
      "ps": [
        {
          "t": "巳",
          "g": "酉",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "子",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊子",
      "k": 9,
      "ps": [
        {
          "t": "寅",
          "g": "巳",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "寅",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "亥",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊子",
      "k": 10,
      "ps": [
        {
          "t": "丑",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "丑",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "亥",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊子",
      "k": 11,
      "ps": [
        {
          "t": "戌",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "戌",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "酉",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊寅",
      "k": 0,
      "ps": [
        {
          "t": "巳",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "申",
          "e": "金",
          "sky": true,
          "earth": true,
          "mask": 3
        },
        {
          "t": "寅",
          "g": "寅",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊寅",
      "k": 1,
      "ps": [
        {
          "t": "辰",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "辰",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊寅",
      "k": 2,
      "ps": [
        {
          "t": "辰",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "辰",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "午",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊寅",
      "k": 3,
      "ps": [
        {
          "t": "申",
          "g": "巳",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "亥",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "寅",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊寅",
      "k": 4,
      "ps": [
        {
          "t": "丑",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "午",
          "g": "寅",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "巳",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊寅",
      "k": 5,
      "ps": [
        {
          "t": "子",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "子",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊寅",
      "k": 6,
      "ps": [
        {
          "t": "寅",
          "g": "申",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "申",
          "g": "寅",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "寅",
          "g": "申",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊寅",
      "k": 7,
      "ps": [
        {
          "t": "子",
          "g": "巳",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "未",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊寅",
      "k": 8,
      "ps": [
        {
          "t": "戌",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "戌",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "午",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "火",
      "gp": [
        {
          "t": "寅",
          "g": "午",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "戌",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "申酉",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "戊寅",
      "k": 9,
      "ps": [
        {
          "t": "寅",
          "g": "巳",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "寅",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "亥",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊寅",
      "k": 10,
      "ps": [
        {
          "t": "丑",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "丑",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "亥",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊寅",
      "k": 11,
      "ps": [
        {
          "t": "子",
          "g": "丑",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "子",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊辰",
      "k": 0,
      "ps": [
        {
          "t": "巳",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "申",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "寅",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊辰",
      "k": 1,
      "ps": [
        {
          "t": "寅",
          "g": "丑",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊辰",
      "k": 2,
      "ps": [
        {
          "t": "申",
          "g": "午",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "申",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "子",
          "g": "戌",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊辰",
      "k": 3,
      "ps": [
        {
          "t": "亥",
          "g": "申",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "寅",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "巳",
          "g": "寅",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊辰",
      "k": 4,
      "ps": [
        {
          "t": "子",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "辰",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "水",
      "gp": [
        {
          "t": "申",
          "g": "辰",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "戌亥",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "戊辰",
      "k": 5,
      "ps": [
        {
          "t": "寅",
          "g": "酉",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊辰",
      "k": 6,
      "ps": [
        {
          "t": "亥",
          "g": "巳",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "巳",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "亥",
          "g": "巳",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊辰",
      "k": 7,
      "ps": [
        {
          "t": "子",
          "g": "巳",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "未",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊辰",
      "k": 8,
      "ps": [
        {
          "t": "子",
          "g": "辰",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "子",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "水",
      "gp": [
        {
          "t": "申",
          "g": "子",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "辰",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "戌亥",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "戊辰",
      "k": 9,
      "ps": [
        {
          "t": "寅",
          "g": "巳",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "寅",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "申",
          "g": "亥",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊辰",
      "k": 10,
      "ps": [
        {
          "t": "丑",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "丑",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "酉",
          "g": "亥",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊辰",
      "k": 11,
      "ps": [
        {
          "t": "卯",
          "g": "辰",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "卯",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊午",
      "k": 0,
      "ps": [
        {
          "t": "巳",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "申",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "寅",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊午",
      "k": 1,
      "ps": [
        {
          "t": "寅",
          "g": "丑",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "午",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊午",
      "k": 2,
      "ps": [
        {
          "t": "申",
          "g": "午",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "戌",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊午",
      "k": 3,
      "ps": [
        {
          "t": "酉",
          "g": "午",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "酉",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "卯",
          "g": "子",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊午",
      "k": 4,
      "ps": [
        {
          "t": "寅",
          "g": "戌",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "寅",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "午",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "火",
      "gp": [
        {
          "t": "寅",
          "g": "戌",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "寅",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "午",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "子丑",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "戊午",
      "k": 5,
      "ps": [
        {
          "t": "辰",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "辰",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "酉",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊午",
      "k": 6,
      "ps": [
        {
          "t": "午",
          "g": "子",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "子",
          "g": "午",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "午",
          "g": "子",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊午",
      "k": 7,
      "ps": [
        {
          "t": "子",
          "g": "巳",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "未",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "寅",
          "g": "未",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊午",
      "k": 8,
      "ps": [
        {
          "t": "戌",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "戌",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "午",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "火",
      "gp": [
        {
          "t": "寅",
          "g": "午",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "戌",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "子丑",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "戊午",
      "k": 9,
      "ps": [
        {
          "t": "寅",
          "g": "巳",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "寅",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "亥",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊午",
      "k": 10,
      "ps": [
        {
          "t": "丑",
          "g": "卯",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "亥",
          "g": "丑",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "酉",
          "g": "亥",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊午",
      "k": 11,
      "ps": [
        {
          "t": "卯",
          "g": "辰",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "卯",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "寅",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊申",
      "k": 0,
      "ps": [
        {
          "t": "巳",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "申",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "寅",
          "e": "木",
          "sky": true,
          "earth": true,
          "mask": 3
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊申",
      "k": 1,
      "ps": [
        {
          "t": "戌",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "申",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊申",
      "k": 2,
      "ps": [
        {
          "t": "子",
          "g": "戌",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "子",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "辰",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊申",
      "k": 3,
      "ps": [
        {
          "t": "寅",
          "g": "亥",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "巳",
          "g": "寅",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "申",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊申",
      "k": 4,
      "ps": [
        {
          "t": "辰",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "辰",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "水",
      "gp": [
        {
          "t": "申",
          "g": "辰",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "寅卯",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "戊申",
      "k": 5,
      "ps": [
        {
          "t": "卯",
          "g": "戌",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "申",
          "g": "卯",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "丑",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊申",
      "k": 6,
      "ps": [
        {
          "t": "寅",
          "g": "申",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "申",
          "g": "寅",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "寅",
          "g": "申",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊申",
      "k": 7,
      "ps": [
        {
          "t": "子",
          "g": "巳",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "未",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊申",
      "k": 8,
      "ps": [
        {
          "t": "子",
          "g": "辰",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "子",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "水",
      "gp": [
        {
          "t": "申",
          "g": "子",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "辰",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "寅卯",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "戊申",
      "k": 9,
      "ps": [
        {
          "t": "寅",
          "g": "巳",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "亥",
          "g": "寅",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "申",
          "g": "亥",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊申",
      "k": 10,
      "ps": [
        {
          "t": "丑",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "亥",
          "g": "丑",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "亥",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊申",
      "k": 11,
      "ps": [
        {
          "t": "卯",
          "g": "辰",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "寅",
          "g": "卯",
          "e": "木",
          "sky": true,
          "earth": true,
          "mask": 3
        },
        {
          "t": "丑",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊戌",
      "k": 0,
      "ps": [
        {
          "t": "巳",
          "g": "巳",
          "e": "火",
          "sky": true,
          "earth": true,
          "mask": 3
        },
        {
          "t": "申",
          "g": "申",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "寅",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊戌",
      "k": 1,
      "ps": [
        {
          "t": "亥",
          "g": "戌",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "亥",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊戌",
      "k": 2,
      "ps": [
        {
          "t": "子",
          "g": "戌",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "子",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "寅",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊戌",
      "k": 3,
      "ps": [
        {
          "t": "亥",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "寅",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊戌",
      "k": 4,
      "ps": [
        {
          "t": "寅",
          "g": "戌",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "寅",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "午",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "火",
      "gp": [
        {
          "t": "寅",
          "g": "戌",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "寅",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "午",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "辰巳",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "戊戌",
      "k": 5,
      "ps": [
        {
          "t": "申",
          "g": "卯",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "丑",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊戌",
      "k": 6,
      "ps": [
        {
          "t": "亥",
          "g": "巳",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "巳",
          "g": "亥",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "亥",
          "g": "巳",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊戌",
      "k": 7,
      "ps": [
        {
          "t": "子",
          "g": "巳",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "未",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "未",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊戌",
      "k": 8,
      "ps": [
        {
          "t": "寅",
          "g": "午",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "戌",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "火",
      "gp": [
        {
          "t": "寅",
          "g": "午",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "戌",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "辰巳",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "戊戌",
      "k": 9,
      "ps": [
        {
          "t": "寅",
          "g": "巳",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "亥",
          "g": "寅",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "亥",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊戌",
      "k": 10,
      "ps": [
        {
          "t": "丑",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "丑",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "亥",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "戊戌",
      "k": 11,
      "ps": [
        {
          "t": "卯",
          "g": "辰",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "寅",
          "g": "卯",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己丑",
      "k": 0,
      "ps": [
        {
          "t": "丑",
          "g": "丑",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "戌",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "未",
          "e": "土",
          "sky": true,
          "earth": true,
          "mask": 3
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己丑",
      "k": 1,
      "ps": [
        {
          "t": "寅",
          "g": "丑",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "寅",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己丑",
      "k": 2,
      "ps": [
        {
          "t": "卯",
          "g": "丑",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "卯",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "巳",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己丑",
      "k": 3,
      "ps": [
        {
          "t": "午",
          "g": "卯",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "戌",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "辰",
          "g": "丑",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己丑",
      "k": 4,
      "ps": [
        {
          "t": "酉",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "丑",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "金",
      "gp": [
        {
          "t": "巳",
          "g": "丑",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "午未",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "己丑",
      "k": 5,
      "ps": [
        {
          "t": "巳",
          "g": "子",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "戌",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己丑",
      "k": 6,
      "ps": [
        {
          "t": "亥",
          "g": "巳",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "丑",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "丑",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己丑",
      "k": 7,
      "ps": [
        {
          "t": "卯",
          "g": "申",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "戌",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己丑",
      "k": 8,
      "ps": [
        {
          "t": "卯",
          "g": "未",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "亥",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "亥",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "未",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "未",
          "g": "亥",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "voids": "午未",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "己丑",
      "k": 9,
      "ps": [
        {
          "t": "子",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "戌",
          "g": "丑",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己丑",
      "k": 10,
      "ps": [
        {
          "t": "亥",
          "g": "丑",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "亥",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "酉",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己丑",
      "k": 11,
      "ps": [
        {
          "t": "子",
          "g": "丑",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "子",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己卯",
      "k": 0,
      "ps": [
        {
          "t": "卯",
          "g": "卯",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "子",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "午",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己卯",
      "k": 1,
      "ps": [
        {
          "t": "辰",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "辰",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己卯",
      "k": 2,
      "ps": [
        {
          "t": "亥",
          "g": "酉",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "丑",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "丑",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己卯",
      "k": 3,
      "ps": [
        {
          "t": "酉",
          "g": "午",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "子",
          "g": "酉",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "卯",
          "g": "子",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己卯",
      "k": 4,
      "ps": [
        {
          "t": "未",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "申酉",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "己卯",
      "k": 5,
      "ps": [
        {
          "t": "巳",
          "g": "子",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "戌",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己卯",
      "k": 6,
      "ps": [
        {
          "t": "卯",
          "g": "酉",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "酉",
          "g": "卯",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "卯",
          "g": "酉",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己卯",
      "k": 7,
      "ps": [
        {
          "t": "戌",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "戌",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "巳",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己卯",
      "k": 8,
      "ps": [
        {
          "t": "未",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "未",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "未",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "申酉",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "己卯",
      "k": 9,
      "ps": [
        {
          "t": "子",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "子",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "午",
          "g": "酉",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己卯",
      "k": 10,
      "ps": [
        {
          "t": "亥",
          "g": "丑",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "亥",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "未",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己卯",
      "k": 11,
      "ps": [
        {
          "t": "丑",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "丑",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "子",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己巳",
      "k": 0,
      "ps": [
        {
          "t": "巳",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "申",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "寅",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己巳",
      "k": 1,
      "ps": [
        {
          "t": "申",
          "g": "未",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "未",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己巳",
      "k": 2,
      "ps": [
        {
          "t": "亥",
          "g": "酉",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "丑",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "卯",
          "g": "丑",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "酉",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "卯",
          "g": "丑",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "戌亥",
      "gSky": 2,
      "gBoth": 2
    },
    {
      "day": "己巳",
      "k": 3,
      "ps": [
        {
          "t": "申",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "申",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "寅",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己巳",
      "k": 4,
      "ps": [
        {
          "t": "酉",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "丑",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "金",
      "gp": [
        {
          "t": "巳",
          "g": "丑",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "戌亥",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "己巳",
      "k": 5,
      "ps": [
        {
          "t": "巳",
          "g": "子",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "巳",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "卯",
          "g": "戌",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己巳",
      "k": 6,
      "ps": [
        {
          "t": "巳",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "亥",
          "g": "巳",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "巳",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己巳",
      "k": 7,
      "ps": [
        {
          "t": "酉",
          "g": "寅",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "辰",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己巳",
      "k": 8,
      "ps": [
        {
          "t": "卯",
          "g": "未",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "卯",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "未",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "卯",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "卯",
          "g": "未",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "voids": "戌亥",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "己巳",
      "k": 9,
      "ps": [
        {
          "t": "寅",
          "g": "巳",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "寅",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "申",
          "g": "亥",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己巳",
      "k": 10,
      "ps": [
        {
          "t": "丑",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "丑",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "酉",
          "g": "亥",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": "金",
      "gp": [
        {
          "t": "巳",
          "g": "未",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "亥",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "丑",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "戌亥",
      "gSky": 3,
      "gBoth": 2
    },
    {
      "day": "己巳",
      "k": 11,
      "ps": [
        {
          "t": "卯",
          "g": "辰",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "卯",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己未",
      "k": 0,
      "ps": [
        {
          "t": "未",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "丑",
          "e": "土",
          "sky": true,
          "earth": true,
          "mask": 3
        },
        {
          "t": "戌",
          "g": "戌",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己未",
      "k": 1,
      "ps": [
        {
          "t": "未",
          "g": "午",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "未",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "未",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己未",
      "k": 2,
      "ps": [
        {
          "t": "酉",
          "g": "未",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "未",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "未",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己未",
      "k": 3,
      "ps": [
        {
          "t": "亥",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己未",
      "k": 4,
      "ps": [
        {
          "t": "亥",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "子丑",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "己未",
      "k": 5,
      "ps": [
        {
          "t": "巳",
          "g": "子",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "戌",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "戌",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己未",
      "k": 6,
      "ps": [
        {
          "t": "巳",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "未",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "丑",
          "g": "未",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己未",
      "k": 7,
      "ps": [
        {
          "t": "酉",
          "g": "寅",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "辰",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己未",
      "k": 8,
      "ps": [
        {
          "t": "卯",
          "g": "未",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "未",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "子丑",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "己未",
      "k": 9,
      "ps": [
        {
          "t": "亥",
          "g": "寅",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己未",
      "k": 10,
      "ps": [
        {
          "t": "丑",
          "g": "卯",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "巳",
          "g": "未",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "未",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己未",
      "k": 11,
      "ps": [
        {
          "t": "卯",
          "g": "辰",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "未",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "未",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己酉",
      "k": 0,
      "ps": [
        {
          "t": "酉",
          "g": "酉",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "丑",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己酉",
      "k": 1,
      "ps": [
        {
          "t": "亥",
          "g": "戌",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "亥",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己酉",
      "k": 2,
      "ps": [
        {
          "t": "丑",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "丑",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "巳",
          "g": "卯",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": "金",
      "gp": [
        {
          "t": "巳",
          "g": "卯",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "酉",
          "g": "未",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "寅卯",
      "gSky": 3,
      "gBoth": 2
    },
    {
      "day": "己酉",
      "k": 3,
      "ps": [
        {
          "t": "卯",
          "g": "子",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "午",
          "g": "卯",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "酉",
          "g": "午",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己酉",
      "k": 4,
      "ps": [
        {
          "t": "亥",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "亥",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "未",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "亥",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "未",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "voids": "寅卯",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "己酉",
      "k": 5,
      "ps": [
        {
          "t": "未",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "子",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "子",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己酉",
      "k": 6,
      "ps": [
        {
          "t": "卯",
          "g": "酉",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "酉",
          "g": "卯",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "卯",
          "g": "酉",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己酉",
      "k": 7,
      "ps": [
        {
          "t": "亥",
          "g": "辰",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "午",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己酉",
      "k": 8,
      "ps": [
        {
          "t": "卯",
          "g": "未",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "亥",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "未",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "卯",
          "g": "未",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "未",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "寅卯",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "己酉",
      "k": 9,
      "ps": [
        {
          "t": "午",
          "g": "酉",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "午",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "子",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己酉",
      "k": 10,
      "ps": [
        {
          "t": "卯",
          "g": "巳",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "丑",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "亥",
          "g": "丑",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "丑",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "巳",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "未",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "寅卯",
      "gSky": 2,
      "gBoth": 2
    },
    {
      "day": "己酉",
      "k": 11,
      "ps": [
        {
          "t": "戌",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "未",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "酉",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己亥",
      "k": 0,
      "ps": [
        {
          "t": "亥",
          "g": "亥",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "丑",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己亥",
      "k": 1,
      "ps": [
        {
          "t": "丑",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "丑",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "寅",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己亥",
      "k": 2,
      "ps": [
        {
          "t": "丑",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "丑",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "卯",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": "金",
      "gp": [
        {
          "t": "巳",
          "g": "卯",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "酉",
          "g": "未",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "辰巳",
      "gSky": 2,
      "gBoth": 2
    },
    {
      "day": "己亥",
      "k": 3,
      "ps": [
        {
          "t": "寅",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "寅",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "申",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己亥",
      "k": 4,
      "ps": [
        {
          "t": "未",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "辰巳",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "己亥",
      "k": 5,
      "ps": [
        {
          "t": "巳",
          "g": "子",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "戌",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "卯",
          "g": "戌",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己亥",
      "k": 6,
      "ps": [
        {
          "t": "巳",
          "g": "亥",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "亥",
          "g": "巳",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "巳",
          "g": "亥",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己亥",
      "k": 7,
      "ps": [
        {
          "t": "午",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "午",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "丑",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己亥",
      "k": 8,
      "ps": [
        {
          "t": "未",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "未",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "未",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "辰巳",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "己亥",
      "k": 9,
      "ps": [
        {
          "t": "巳",
          "g": "申",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "寅",
          "g": "巳",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "亥",
          "g": "寅",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己亥",
      "k": 10,
      "ps": [
        {
          "t": "卯",
          "g": "巳",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "丑",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "丑",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "己亥",
      "k": 11,
      "ps": [
        {
          "t": "戌",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "戌",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "酉",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚子",
      "k": 0,
      "ps": [
        {
          "t": "申",
          "g": "申",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "寅",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "巳",
          "e": "火",
          "sky": true,
          "earth": true,
          "mask": 3
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚子",
      "k": 1,
      "ps": [
        {
          "t": "寅",
          "g": "丑",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "寅",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "卯",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚子",
      "k": 2,
      "ps": [
        {
          "t": "辰",
          "g": "寅",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "午",
          "g": "辰",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "申",
          "g": "午",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚子",
      "k": 3,
      "ps": [
        {
          "t": "午",
          "g": "卯",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "午",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "酉",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚子",
      "k": 4,
      "ps": [
        {
          "t": "辰",
          "g": "子",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "申",
          "g": "辰",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "子",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "水",
      "gp": [
        {
          "t": "申",
          "g": "辰",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "子",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "子",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "voids": "辰巳",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "庚子",
      "k": 5,
      "ps": [
        {
          "t": "巳",
          "g": "子",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "戌",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "卯",
          "g": "戌",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚子",
      "k": 6,
      "ps": [
        {
          "t": "寅",
          "g": "申",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "寅",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "申",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚子",
      "k": 7,
      "ps": [
        {
          "t": "戌",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "戌",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "子",
          "g": "巳",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚子",
      "k": 8,
      "ps": [
        {
          "t": "子",
          "g": "辰",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "申",
          "g": "子",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "申",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": "水",
      "gp": [
        {
          "t": "申",
          "g": "子",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "辰",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "辰",
          "g": "申",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "voids": "辰巳",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "庚子",
      "k": 9,
      "ps": [
        {
          "t": "午",
          "g": "酉",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "午",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚子",
      "k": 10,
      "ps": [
        {
          "t": "午",
          "g": "申",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "午",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "寅",
          "g": "辰",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": "火",
      "gp": [
        {
          "t": "寅",
          "g": "辰",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "午",
          "g": "申",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "辰巳",
      "gSky": 3,
      "gBoth": 2
    },
    {
      "day": "庚子",
      "k": 11,
      "ps": [
        {
          "t": "戌",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "戌",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "酉",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚寅",
      "k": 0,
      "ps": [
        {
          "t": "申",
          "g": "申",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "寅",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚寅",
      "k": 1,
      "ps": [
        {
          "t": "辰",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "辰",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "巳",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚寅",
      "k": 2,
      "ps": [
        {
          "t": "辰",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "辰",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "申",
          "g": "午",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚寅",
      "k": 3,
      "ps": [
        {
          "t": "申",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚寅",
      "k": 4,
      "ps": [
        {
          "t": "辰",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "辰",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "水",
      "gp": [
        {
          "t": "申",
          "g": "辰",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "午未",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "庚寅",
      "k": 5,
      "ps": [
        {
          "t": "子",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "巳",
          "g": "子",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚寅",
      "k": 6,
      "ps": [
        {
          "t": "寅",
          "g": "申",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "寅",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "申",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚寅",
      "k": 7,
      "ps": [
        {
          "t": "戌",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "戌",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "巳",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚寅",
      "k": 8,
      "ps": [
        {
          "t": "子",
          "g": "辰",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "子",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "水",
      "gp": [
        {
          "t": "申",
          "g": "子",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "辰",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "午未",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "庚寅",
      "k": 9,
      "ps": [
        {
          "t": "巳",
          "g": "申",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "巳",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "寅",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚寅",
      "k": 10,
      "ps": [
        {
          "t": "午",
          "g": "申",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "辰",
          "g": "午",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "寅",
          "g": "辰",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚寅",
      "k": 11,
      "ps": [
        {
          "t": "子",
          "g": "丑",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "子",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚辰",
      "k": 0,
      "ps": [
        {
          "t": "申",
          "g": "申",
          "e": "金",
          "sky": true,
          "earth": true,
          "mask": 3
        },
        {
          "t": "寅",
          "g": "寅",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚辰",
      "k": 1,
      "ps": [
        {
          "t": "午",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "午",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "未",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚辰",
      "k": 2,
      "ps": [
        {
          "t": "申",
          "g": "午",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "戌",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "子",
          "g": "戌",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚辰",
      "k": 3,
      "ps": [
        {
          "t": "寅",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "寅",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "巳",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚辰",
      "k": 4,
      "ps": [
        {
          "t": "辰",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "辰",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "子",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": "水",
      "gp": [
        {
          "t": "申",
          "g": "辰",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "子",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "辰",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "申酉",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "庚辰",
      "k": 5,
      "ps": [
        {
          "t": "寅",
          "g": "酉",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "未",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚辰",
      "k": 6,
      "ps": [
        {
          "t": "寅",
          "g": "申",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "申",
          "g": "寅",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "寅",
          "g": "申",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚辰",
      "k": 7,
      "ps": [
        {
          "t": "午",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "午",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "丑",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚辰",
      "k": 8,
      "ps": [
        {
          "t": "子",
          "g": "辰",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "子",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "辰",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": "水",
      "gp": [
        {
          "t": "申",
          "g": "子",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "子",
          "g": "辰",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "voids": "申酉",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "庚辰",
      "k": 9,
      "ps": [
        {
          "t": "巳",
          "g": "申",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "寅",
          "g": "巳",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "寅",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚辰",
      "k": 10,
      "ps": [
        {
          "t": "寅",
          "g": "辰",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "寅",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "火",
      "gp": [
        {
          "t": "寅",
          "g": "辰",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "申",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "戌",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "申酉",
      "gSky": 3,
      "gBoth": 2
    },
    {
      "day": "庚辰",
      "k": 11,
      "ps": [
        {
          "t": "卯",
          "g": "辰",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "卯",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚午",
      "k": 0,
      "ps": [
        {
          "t": "申",
          "g": "申",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "寅",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚午",
      "k": 1,
      "ps": [
        {
          "t": "戌",
          "g": "酉",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "未",
          "g": "午",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "申",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚午",
      "k": 2,
      "ps": [
        {
          "t": "申",
          "g": "午",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "申",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "子",
          "g": "戌",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚午",
      "k": 3,
      "ps": [
        {
          "t": "酉",
          "g": "午",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "酉",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "子",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚午",
      "k": 4,
      "ps": [
        {
          "t": "辰",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "辰",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "水",
      "gp": [
        {
          "t": "申",
          "g": "辰",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "戌亥",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "庚午",
      "k": 5,
      "ps": [
        {
          "t": "辰",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "酉",
          "g": "辰",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "酉",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚午",
      "k": 6,
      "ps": [
        {
          "t": "寅",
          "g": "申",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "寅",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "申",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚午",
      "k": 7,
      "ps": [
        {
          "t": "戌",
          "g": "卯",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "巳",
          "g": "戌",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "子",
          "g": "巳",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚午",
      "k": 8,
      "ps": [
        {
          "t": "子",
          "g": "辰",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "子",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "水",
      "gp": [
        {
          "t": "申",
          "g": "子",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "辰",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "戌亥",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "庚午",
      "k": 9,
      "ps": [
        {
          "t": "巳",
          "g": "申",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "巳",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "寅",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚午",
      "k": 10,
      "ps": [
        {
          "t": "寅",
          "g": "辰",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "寅",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "子",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": "火",
      "gp": [
        {
          "t": "寅",
          "g": "辰",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "申",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "子",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "voids": "戌亥",
      "gSky": 2,
      "gBoth": 2
    },
    {
      "day": "庚午",
      "k": 11,
      "ps": [
        {
          "t": "午",
          "g": "未",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "午",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚申",
      "k": 0,
      "ps": [
        {
          "t": "申",
          "g": "申",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "寅",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚申",
      "k": 1,
      "ps": [
        {
          "t": "亥",
          "g": "戌",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "申",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "申",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚申",
      "k": 2,
      "ps": [
        {
          "t": "子",
          "g": "戌",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "寅",
          "g": "子",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "辰",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚申",
      "k": 3,
      "ps": [
        {
          "t": "丑",
          "g": "戌",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "亥",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚申",
      "k": 4,
      "ps": [
        {
          "t": "辰",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "申",
          "g": "辰",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "申",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": "水",
      "gp": [
        {
          "t": "申",
          "g": "辰",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "申",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "辰",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "voids": "子丑",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "庚申",
      "k": 5,
      "ps": [
        {
          "t": "卯",
          "g": "戌",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "申",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "丑",
          "g": "申",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚申",
      "k": 6,
      "ps": [
        {
          "t": "寅",
          "g": "申",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "寅",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "申",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚申",
      "k": 7,
      "ps": [
        {
          "t": "戌",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "戌",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "巳",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚申",
      "k": 8,
      "ps": [
        {
          "t": "子",
          "g": "辰",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "申",
          "g": "子",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "辰",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "水",
      "gp": [
        {
          "t": "申",
          "g": "子",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "子",
          "g": "辰",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "辰",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "子丑",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "庚申",
      "k": 9,
      "ps": [
        {
          "t": "巳",
          "g": "申",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "巳",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "寅",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚申",
      "k": 10,
      "ps": [
        {
          "t": "午",
          "g": "申",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "午",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "辰",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚申",
      "k": 11,
      "ps": [
        {
          "t": "酉",
          "g": "戌",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚戌",
      "k": 0,
      "ps": [
        {
          "t": "申",
          "g": "申",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "寅",
          "e": "木",
          "sky": true,
          "earth": true,
          "mask": 3
        },
        {
          "t": "巳",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚戌",
      "k": 1,
      "ps": [
        {
          "t": "亥",
          "g": "戌",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "亥",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚戌",
      "k": 2,
      "ps": [
        {
          "t": "子",
          "g": "戌",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "子",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "辰",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚戌",
      "k": 3,
      "ps": [
        {
          "t": "寅",
          "g": "亥",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "巳",
          "g": "寅",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "申",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚戌",
      "k": 4,
      "ps": [
        {
          "t": "辰",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "辰",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "水",
      "gp": [
        {
          "t": "申",
          "g": "辰",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "寅卯",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "庚戌",
      "k": 5,
      "ps": [
        {
          "t": "申",
          "g": "卯",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "丑",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "丑",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚戌",
      "k": 6,
      "ps": [
        {
          "t": "寅",
          "g": "申",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "申",
          "g": "寅",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "寅",
          "g": "申",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚戌",
      "k": 7,
      "ps": [
        {
          "t": "戌",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "巳",
          "g": "戌",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "巳",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚戌",
      "k": 8,
      "ps": [
        {
          "t": "子",
          "g": "辰",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "子",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "水",
      "gp": [
        {
          "t": "申",
          "g": "子",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "辰",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "寅卯",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "庚戌",
      "k": 9,
      "ps": [
        {
          "t": "巳",
          "g": "申",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "巳",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "亥",
          "g": "寅",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚戌",
      "k": 10,
      "ps": [
        {
          "t": "午",
          "g": "申",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "午",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "辰",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "庚戌",
      "k": 11,
      "ps": [
        {
          "t": "午",
          "g": "未",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "午",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛丑",
      "k": 0,
      "ps": [
        {
          "t": "丑",
          "g": "丑",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "戌",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛丑",
      "k": 1,
      "ps": [
        {
          "t": "寅",
          "g": "丑",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "寅",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "卯",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛丑",
      "k": 2,
      "ps": [
        {
          "t": "卯",
          "g": "丑",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "卯",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "未",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛丑",
      "k": 3,
      "ps": [
        {
          "t": "巳",
          "g": "寅",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "丑",
          "g": "戌",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "戌",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛丑",
      "k": 4,
      "ps": [
        {
          "t": "酉",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "丑",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "丑",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": "金",
      "gp": [
        {
          "t": "巳",
          "g": "丑",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "酉",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "丑",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "辰巳",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "辛丑",
      "k": 5,
      "ps": [
        {
          "t": "卯",
          "g": "戌",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "卯",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛丑",
      "k": 6,
      "ps": [
        {
          "t": "亥",
          "g": "巳",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "未",
          "g": "丑",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "戌",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛丑",
      "k": 7,
      "ps": [
        {
          "t": "卯",
          "g": "申",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "戌",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛丑",
      "k": 8,
      "ps": [
        {
          "t": "巳",
          "g": "酉",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "丑",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "酉",
          "g": "丑",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "金",
      "gp": [
        {
          "t": "巳",
          "g": "酉",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "酉",
          "g": "丑",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "voids": "辰巳",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "辛丑",
      "k": 9,
      "ps": [
        {
          "t": "巳",
          "g": "申",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "未",
          "g": "戌",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "戌",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛丑",
      "k": 10,
      "ps": [
        {
          "t": "亥",
          "g": "丑",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "亥",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛丑",
      "k": 11,
      "ps": [
        {
          "t": "子",
          "g": "丑",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "子",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛卯",
      "k": 0,
      "ps": [
        {
          "t": "卯",
          "g": "卯",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "子",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "午",
          "e": "火",
          "sky": true,
          "earth": true,
          "mask": 3
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛卯",
      "k": 1,
      "ps": [
        {
          "t": "辰",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "辰",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "巳",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛卯",
      "k": 2,
      "ps": [
        {
          "t": "巳",
          "g": "卯",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "巳",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "酉",
          "g": "未",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛卯",
      "k": 3,
      "ps": [
        {
          "t": "酉",
          "g": "午",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "子",
          "g": "酉",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "子",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛卯",
      "k": 4,
      "ps": [
        {
          "t": "未",
          "g": "卯",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "亥",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "卯",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "卯",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "卯",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "voids": "午未",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "辛卯",
      "k": 5,
      "ps": [
        {
          "t": "卯",
          "g": "戌",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "卯",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛卯",
      "k": 6,
      "ps": [
        {
          "t": "卯",
          "g": "酉",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "卯",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "酉",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛卯",
      "k": 7,
      "ps": [
        {
          "t": "戌",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "戌",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "巳",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛卯",
      "k": 8,
      "ps": [
        {
          "t": "未",
          "g": "亥",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "卯",
          "g": "未",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "亥",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "未",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "未",
          "g": "亥",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "voids": "午未",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "辛卯",
      "k": 9,
      "ps": [
        {
          "t": "子",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "戌",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "子",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛卯",
      "k": 10,
      "ps": [
        {
          "t": "亥",
          "g": "丑",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "亥",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "酉",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛卯",
      "k": 11,
      "ps": [
        {
          "t": "丑",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "丑",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "子",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛巳",
      "k": 0,
      "ps": [
        {
          "t": "巳",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "申",
          "e": "金",
          "sky": true,
          "earth": true,
          "mask": 3
        },
        {
          "t": "寅",
          "g": "寅",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛巳",
      "k": 1,
      "ps": [
        {
          "t": "午",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "午",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "未",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛巳",
      "k": 2,
      "ps": [
        {
          "t": "寅",
          "g": "子",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "辰",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛巳",
      "k": 3,
      "ps": [
        {
          "t": "申",
          "g": "巳",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "亥",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "寅",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛巳",
      "k": 4,
      "ps": [
        {
          "t": "酉",
          "g": "巳",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "丑",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "巳",
          "g": "丑",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "金",
      "gp": [
        {
          "t": "巳",
          "g": "丑",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "巳",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "丑",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "voids": "申酉",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "辛巳",
      "k": 5,
      "ps": [
        {
          "t": "卯",
          "g": "戌",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "卯",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "丑",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛巳",
      "k": 6,
      "ps": [
        {
          "t": "巳",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "巳",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛巳",
      "k": 7,
      "ps": [
        {
          "t": "未",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "未",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "寅",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛巳",
      "k": 8,
      "ps": [
        {
          "t": "午",
          "g": "戌",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "午",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "火",
      "gp": [
        {
          "t": "寅",
          "g": "午",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "戌",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "申酉",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "辛巳",
      "k": 9,
      "ps": [
        {
          "t": "寅",
          "g": "巳",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "寅",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "亥",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛巳",
      "k": 10,
      "ps": [
        {
          "t": "丑",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "丑",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "亥",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛巳",
      "k": 11,
      "ps": [
        {
          "t": "卯",
          "g": "辰",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "卯",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛未",
      "k": 0,
      "ps": [
        {
          "t": "未",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "丑",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "戌",
          "e": "土",
          "sky": true,
          "earth": true,
          "mask": 3
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛未",
      "k": 1,
      "ps": [
        {
          "t": "申",
          "g": "未",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "戌",
          "e": "水",
          "sky": true,
          "earth": true,
          "mask": 3
        },
        {
          "t": "申",
          "g": "未",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛未",
      "k": 2,
      "ps": [
        {
          "t": "寅",
          "g": "子",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "辰",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛未",
      "k": 3,
      "ps": [
        {
          "t": "亥",
          "g": "申",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "丑",
          "g": "戌",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "丑",
          "g": "戌",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛未",
      "k": 4,
      "ps": [
        {
          "t": "亥",
          "g": "未",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "卯",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "未",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "未",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "卯",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "未",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "戌亥",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "辛未",
      "k": 5,
      "ps": [
        {
          "t": "巳",
          "g": "子",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "巳",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "卯",
          "g": "戌",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛未",
      "k": 6,
      "ps": [
        {
          "t": "巳",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "丑",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "戌",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛未",
      "k": 7,
      "ps": [
        {
          "t": "酉",
          "g": "寅",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "辰",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛未",
      "k": 8,
      "ps": [
        {
          "t": "卯",
          "g": "未",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "卯",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "未",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "卯",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "卯",
          "g": "未",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "voids": "戌亥",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "辛未",
      "k": 9,
      "ps": [
        {
          "t": "亥",
          "g": "寅",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "未",
          "g": "戌",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "未",
          "g": "戌",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛未",
      "k": 10,
      "ps": [
        {
          "t": "午",
          "g": "申",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "午",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "辰",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛未",
      "k": 11,
      "ps": [
        {
          "t": "巳",
          "g": "午",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "辰",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛酉",
      "k": 0,
      "ps": [
        {
          "t": "酉",
          "g": "酉",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "戌",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛酉",
      "k": 1,
      "ps": [
        {
          "t": "亥",
          "g": "戌",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "亥",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "丑",
          "g": "子",
          "e": "土",
          "sky": true,
          "earth": true,
          "mask": 3
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛酉",
      "k": 2,
      "ps": [
        {
          "t": "丑",
          "g": "亥",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "卯",
          "g": "丑",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "巳",
          "g": "卯",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛酉",
      "k": 3,
      "ps": [
        {
          "t": "卯",
          "g": "子",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "午",
          "g": "卯",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "午",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛酉",
      "k": 4,
      "ps": [
        {
          "t": "寅",
          "g": "戌",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "寅",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "午",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "火",
      "gp": [
        {
          "t": "寅",
          "g": "戌",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "寅",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "午",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "子丑",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "辛酉",
      "k": 5,
      "ps": [
        {
          "t": "未",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "未",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "巳",
          "g": "子",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛酉",
      "k": 6,
      "ps": [
        {
          "t": "卯",
          "g": "酉",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "卯",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "酉",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛酉",
      "k": 7,
      "ps": [
        {
          "t": "亥",
          "g": "辰",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "午",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛酉",
      "k": 8,
      "ps": [
        {
          "t": "巳",
          "g": "酉",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "巳",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "酉",
          "g": "丑",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": "金",
      "gp": [
        {
          "t": "巳",
          "g": "酉",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "丑",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "丑",
          "g": "巳",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "voids": "子丑",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "辛酉",
      "k": 9,
      "ps": [
        {
          "t": "午",
          "g": "酉",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "午",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "卯",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛酉",
      "k": 10,
      "ps": [
        {
          "t": "午",
          "g": "申",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "午",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "辰",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛酉",
      "k": 11,
      "ps": [
        {
          "t": "丑",
          "g": "寅",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "酉",
          "g": "戌",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "戌",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛亥",
      "k": 0,
      "ps": [
        {
          "t": "亥",
          "g": "亥",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "戌",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛亥",
      "k": 1,
      "ps": [
        {
          "t": "丑",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "丑",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "卯",
          "g": "寅",
          "e": "木",
          "sky": true,
          "earth": true,
          "mask": 3
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛亥",
      "k": 2,
      "ps": [
        {
          "t": "丑",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "丑",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "巳",
          "g": "卯",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛亥",
      "k": 3,
      "ps": [
        {
          "t": "巳",
          "g": "寅",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "申",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛亥",
      "k": 4,
      "ps": [
        {
          "t": "未",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "亥",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "亥",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "亥",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "未",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "voids": "寅卯",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "辛亥",
      "k": 5,
      "ps": [
        {
          "t": "卯",
          "g": "戌",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "申",
          "g": "卯",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "丑",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛亥",
      "k": 6,
      "ps": [
        {
          "t": "巳",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "巳",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛亥",
      "k": 7,
      "ps": [
        {
          "t": "午",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "午",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "丑",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛亥",
      "k": 8,
      "ps": [
        {
          "t": "未",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "未",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "亥",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "卯",
          "g": "未",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "未",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "寅卯",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "辛亥",
      "k": 9,
      "ps": [
        {
          "t": "巳",
          "g": "申",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "巳",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "亥",
          "g": "寅",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛亥",
      "k": 10,
      "ps": [
        {
          "t": "午",
          "g": "申",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "午",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "辰",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "辛亥",
      "k": 11,
      "ps": [
        {
          "t": "戌",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "戌",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "酉",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬子",
      "k": 0,
      "ps": [
        {
          "t": "亥",
          "g": "亥",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "子",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "卯",
          "e": "木",
          "sky": true,
          "earth": true,
          "mask": 3
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬子",
      "k": 1,
      "ps": [
        {
          "t": "寅",
          "g": "丑",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "卯",
          "g": "寅",
          "e": "木",
          "sky": true,
          "earth": true,
          "mask": 3
        },
        {
          "t": "辰",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬子",
      "k": 2,
      "ps": [
        {
          "t": "辰",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "午",
          "g": "辰",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "午",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬子",
      "k": 3,
      "ps": [
        {
          "t": "午",
          "g": "卯",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "酉",
          "g": "午",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "酉",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬子",
      "k": 4,
      "ps": [
        {
          "t": "未",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "亥",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "亥",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "亥",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "未",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "voids": "寅卯",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "壬子",
      "k": 5,
      "ps": [
        {
          "t": "巳",
          "g": "子",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "戌",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬子",
      "k": 6,
      "ps": [
        {
          "t": "午",
          "g": "子",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "午",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "子",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬子",
      "k": 7,
      "ps": [
        {
          "t": "午",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "午",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "丑",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬子",
      "k": 8,
      "ps": [
        {
          "t": "未",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "未",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "亥",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "卯",
          "g": "未",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "未",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "寅卯",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "壬子",
      "k": 9,
      "ps": [
        {
          "t": "午",
          "g": "酉",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "午",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "子",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬子",
      "k": 10,
      "ps": [
        {
          "t": "戌",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "戌",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "申",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬子",
      "k": 11,
      "ps": [
        {
          "t": "戌",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "戌",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "酉",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬寅",
      "k": 0,
      "ps": [
        {
          "t": "亥",
          "g": "亥",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "寅",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "巳",
          "e": "火",
          "sky": true,
          "earth": true,
          "mask": 3
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬寅",
      "k": 1,
      "ps": [
        {
          "t": "辰",
          "g": "卯",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "巳",
          "g": "辰",
          "e": "火",
          "sky": true,
          "earth": true,
          "mask": 3
        },
        {
          "t": "午",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬寅",
      "k": 2,
      "ps": [
        {
          "t": "辰",
          "g": "寅",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "午",
          "g": "辰",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "申",
          "g": "午",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬寅",
      "k": 3,
      "ps": [
        {
          "t": "申",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "亥",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬寅",
      "k": 4,
      "ps": [
        {
          "t": "未",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "辰巳",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "壬寅",
      "k": 5,
      "ps": [
        {
          "t": "子",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "子",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "戌",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬寅",
      "k": 6,
      "ps": [
        {
          "t": "寅",
          "g": "申",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "寅",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "申",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬寅",
      "k": 7,
      "ps": [
        {
          "t": "午",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "午",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "丑",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬寅",
      "k": 8,
      "ps": [
        {
          "t": "戌",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "戌",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "午",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "火",
      "gp": [
        {
          "t": "寅",
          "g": "午",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "戌",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "辰巳",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "壬寅",
      "k": 9,
      "ps": [
        {
          "t": "巳",
          "g": "申",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "寅",
          "g": "巳",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "亥",
          "g": "寅",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬寅",
      "k": 10,
      "ps": [
        {
          "t": "戌",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "戌",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "申",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬寅",
      "k": 11,
      "ps": [
        {
          "t": "子",
          "g": "丑",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "子",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬辰",
      "k": 0,
      "ps": [
        {
          "t": "亥",
          "g": "亥",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "辰",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "戌",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬辰",
      "k": 1,
      "ps": [
        {
          "t": "丑",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "丑",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "寅",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬辰",
      "k": 2,
      "ps": [
        {
          "t": "申",
          "g": "午",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "戌",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "戌",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬辰",
      "k": 3,
      "ps": [
        {
          "t": "戌",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "丑",
          "g": "戌",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "丑",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬辰",
      "k": 4,
      "ps": [
        {
          "t": "未",
          "g": "卯",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "亥",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "卯",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "卯",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "卯",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "voids": "午未",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "壬辰",
      "k": 5,
      "ps": [
        {
          "t": "寅",
          "g": "酉",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "寅",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "子",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬辰",
      "k": 6,
      "ps": [
        {
          "t": "巳",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "巳",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬辰",
      "k": 7,
      "ps": [
        {
          "t": "午",
          "g": "亥",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "丑",
          "g": "午",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "申",
          "g": "丑",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬辰",
      "k": 8,
      "ps": [
        {
          "t": "子",
          "g": "辰",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "子",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "水",
      "gp": [
        {
          "t": "申",
          "g": "子",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "辰",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "午未",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "壬辰",
      "k": 9,
      "ps": [
        {
          "t": "巳",
          "g": "申",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "巳",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "寅",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬辰",
      "k": 10,
      "ps": [
        {
          "t": "寅",
          "g": "辰",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "寅",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬辰",
      "k": 11,
      "ps": [
        {
          "t": "戌",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "戌",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "酉",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬午",
      "k": 0,
      "ps": [
        {
          "t": "亥",
          "g": "亥",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "午",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "子",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬午",
      "k": 1,
      "ps": [
        {
          "t": "丑",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "丑",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "寅",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬午",
      "k": 2,
      "ps": [
        {
          "t": "申",
          "g": "午",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "戌",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "子",
          "g": "戌",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬午",
      "k": 3,
      "ps": [
        {
          "t": "酉",
          "g": "午",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "子",
          "g": "酉",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "卯",
          "g": "子",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬午",
      "k": 4,
      "ps": [
        {
          "t": "未",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "申酉",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "壬午",
      "k": 5,
      "ps": [
        {
          "t": "辰",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "辰",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "寅",
          "g": "酉",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬午",
      "k": 6,
      "ps": [
        {
          "t": "午",
          "g": "子",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "午",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "子",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬午",
      "k": 7,
      "ps": [
        {
          "t": "午",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "午",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "丑",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬午",
      "k": 8,
      "ps": [
        {
          "t": "戌",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "戌",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "午",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "火",
      "gp": [
        {
          "t": "寅",
          "g": "午",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "戌",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "申酉",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "壬午",
      "k": 9,
      "ps": [
        {
          "t": "巳",
          "g": "申",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "寅",
          "g": "巳",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "寅",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬午",
      "k": 10,
      "ps": [
        {
          "t": "寅",
          "g": "辰",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "寅",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬午",
      "k": 11,
      "ps": [
        {
          "t": "戌",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "戌",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "申",
          "g": "酉",
          "e": "金",
          "sky": true,
          "earth": true,
          "mask": 3
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬申",
      "k": 0,
      "ps": [
        {
          "t": "亥",
          "g": "亥",
          "e": "水",
          "sky": true,
          "earth": true,
          "mask": 3
        },
        {
          "t": "申",
          "g": "申",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "寅",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬申",
      "k": 1,
      "ps": [
        {
          "t": "丑",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "丑",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "寅",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬申",
      "k": 2,
      "ps": [
        {
          "t": "子",
          "g": "戌",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "寅",
          "g": "子",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬申",
      "k": 3,
      "ps": [
        {
          "t": "巳",
          "g": "寅",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "申",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬申",
      "k": 4,
      "ps": [
        {
          "t": "未",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "未",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "卯",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "未",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "卯",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "未",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "戌亥",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "壬申",
      "k": 5,
      "ps": [
        {
          "t": "辰",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "酉",
          "g": "辰",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "酉",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬申",
      "k": 6,
      "ps": [
        {
          "t": "寅",
          "g": "申",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "寅",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "申",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬申",
      "k": 7,
      "ps": [
        {
          "t": "午",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "丑",
          "g": "午",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "丑",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬申",
      "k": 8,
      "ps": [
        {
          "t": "子",
          "g": "辰",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "子",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "水",
      "gp": [
        {
          "t": "申",
          "g": "子",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "辰",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "戌亥",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "壬申",
      "k": 9,
      "ps": [
        {
          "t": "巳",
          "g": "申",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "巳",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "寅",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬申",
      "k": 10,
      "ps": [
        {
          "t": "午",
          "g": "申",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "午",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "辰",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬申",
      "k": 11,
      "ps": [
        {
          "t": "戌",
          "g": "亥",
          "e": "土",
          "sky": true,
          "earth": true,
          "mask": 3
        },
        {
          "t": "酉",
          "g": "戌",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "申",
          "g": "酉",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬戌",
      "k": 0,
      "ps": [
        {
          "t": "亥",
          "g": "亥",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "戌",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬戌",
      "k": 1,
      "ps": [
        {
          "t": "亥",
          "g": "戌",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "亥",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "丑",
          "g": "子",
          "e": "土",
          "sky": true,
          "earth": true,
          "mask": 3
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬戌",
      "k": 2,
      "ps": [
        {
          "t": "子",
          "g": "戌",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "寅",
          "g": "子",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "辰",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬戌",
      "k": 3,
      "ps": [
        {
          "t": "辰",
          "g": "丑",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "未",
          "g": "辰",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬戌",
      "k": 4,
      "ps": [
        {
          "t": "未",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "子丑",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "壬戌",
      "k": 5,
      "ps": [
        {
          "t": "辰",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "辰",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "酉",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬戌",
      "k": 6,
      "ps": [
        {
          "t": "巳",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "巳",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬戌",
      "k": 7,
      "ps": [
        {
          "t": "午",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "午",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "申",
          "g": "丑",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬戌",
      "k": 8,
      "ps": [
        {
          "t": "未",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "未",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "未",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "子丑",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "壬戌",
      "k": 9,
      "ps": [
        {
          "t": "巳",
          "g": "申",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "巳",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "寅",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬戌",
      "k": 10,
      "ps": [
        {
          "t": "午",
          "g": "申",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "午",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "辰",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "壬戌",
      "k": 11,
      "ps": [
        {
          "t": "戌",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "戌",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "酉",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸丑",
      "k": 0,
      "ps": [
        {
          "t": "丑",
          "g": "丑",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "戌",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸丑",
      "k": 1,
      "ps": [
        {
          "t": "寅",
          "g": "丑",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "卯",
          "g": "寅",
          "e": "木",
          "sky": true,
          "earth": true,
          "mask": 3
        },
        {
          "t": "辰",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸丑",
      "k": 2,
      "ps": [
        {
          "t": "卯",
          "g": "丑",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "巳",
          "g": "卯",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "未",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸丑",
      "k": 3,
      "ps": [
        {
          "t": "辰",
          "g": "丑",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "辰",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸丑",
      "k": 4,
      "ps": [
        {
          "t": "酉",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "丑",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "金",
      "gp": [
        {
          "t": "巳",
          "g": "丑",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "寅卯",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "癸丑",
      "k": 5,
      "ps": [
        {
          "t": "午",
          "g": "丑",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "午",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸丑",
      "k": 6,
      "ps": [
        {
          "t": "未",
          "g": "丑",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "丑",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸丑",
      "k": 7,
      "ps": [
        {
          "t": "卯",
          "g": "申",
          "e": "木",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "戌",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "巳",
          "g": "戌",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸丑",
      "k": 8,
      "ps": [
        {
          "t": "巳",
          "g": "酉",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "丑",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "金",
      "gp": [
        {
          "t": "巳",
          "g": "酉",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "丑",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "寅卯",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "癸丑",
      "k": 9,
      "ps": [
        {
          "t": "戌",
          "g": "丑",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "戌",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸丑",
      "k": 10,
      "ps": [
        {
          "t": "亥",
          "g": "丑",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "亥",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸丑",
      "k": 11,
      "ps": [
        {
          "t": "子",
          "g": "丑",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "子",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "寅卯",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸卯",
      "k": 0,
      "ps": [
        {
          "t": "丑",
          "g": "丑",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "戌",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸卯",
      "k": 1,
      "ps": [
        {
          "t": "辰",
          "g": "卯",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "巳",
          "g": "辰",
          "e": "火",
          "sky": true,
          "earth": true,
          "mask": 3
        },
        {
          "t": "午",
          "g": "巳",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸卯",
      "k": 2,
      "ps": [
        {
          "t": "未",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "酉",
          "g": "未",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "酉",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "酉",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "丑",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "voids": "辰巳",
      "gSky": 3,
      "gBoth": 2
    },
    {
      "day": "癸卯",
      "k": 3,
      "ps": [
        {
          "t": "酉",
          "g": "午",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "酉",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "子",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸卯",
      "k": 4,
      "ps": [
        {
          "t": "酉",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "丑",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "丑",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": "金",
      "gp": [
        {
          "t": "巳",
          "g": "丑",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "酉",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "丑",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "辰巳",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "癸卯",
      "k": 5,
      "ps": [
        {
          "t": "午",
          "g": "丑",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "午",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "亥",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸卯",
      "k": 6,
      "ps": [
        {
          "t": "卯",
          "g": "酉",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "卯",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "酉",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸卯",
      "k": 7,
      "ps": [
        {
          "t": "卯",
          "g": "申",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "戌",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸卯",
      "k": 8,
      "ps": [
        {
          "t": "未",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "未",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "未",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "辰巳",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "癸卯",
      "k": 9,
      "ps": [
        {
          "t": "戌",
          "g": "丑",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "戌",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "未",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸卯",
      "k": 10,
      "ps": [
        {
          "t": "亥",
          "g": "丑",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "亥",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸卯",
      "k": 11,
      "ps": [
        {
          "t": "丑",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "丑",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "子",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "辰巳",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸巳",
      "k": 0,
      "ps": [
        {
          "t": "丑",
          "g": "丑",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "戌",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "未",
          "e": "土",
          "sky": true,
          "earth": true,
          "mask": 3
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸巳",
      "k": 1,
      "ps": [
        {
          "t": "未",
          "g": "午",
          "e": "土",
          "sky": true,
          "earth": true,
          "mask": 3
        },
        {
          "t": "申",
          "g": "未",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "酉",
          "g": "申",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸巳",
      "k": 2,
      "ps": [
        {
          "t": "未",
          "g": "巳",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "酉",
          "g": "未",
          "e": "金",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "亥",
          "g": "酉",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "酉",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "丑",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "巳",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "voids": "午未",
      "gSky": 2,
      "gBoth": 2
    },
    {
      "day": "癸巳",
      "k": 3,
      "ps": [
        {
          "t": "申",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "申",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "亥",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸巳",
      "k": 4,
      "ps": [
        {
          "t": "酉",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "丑",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "金",
      "gp": [
        {
          "t": "巳",
          "g": "丑",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "午未",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "癸巳",
      "k": 5,
      "ps": [
        {
          "t": "午",
          "g": "丑",
          "e": "火",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "亥",
          "g": "午",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "辰",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸巳",
      "k": 6,
      "ps": [
        {
          "t": "巳",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "巳",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸巳",
      "k": 7,
      "ps": [
        {
          "t": "卯",
          "g": "申",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "戌",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸巳",
      "k": 8,
      "ps": [
        {
          "t": "巳",
          "g": "酉",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "丑",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "金",
      "gp": [
        {
          "t": "巳",
          "g": "酉",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "丑",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "午未",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "癸巳",
      "k": 9,
      "ps": [
        {
          "t": "戌",
          "g": "丑",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "戌",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "辰",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸巳",
      "k": 10,
      "ps": [
        {
          "t": "丑",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "丑",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "亥",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸巳",
      "k": 11,
      "ps": [
        {
          "t": "卯",
          "g": "辰",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "卯",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "午未",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸未",
      "k": 0,
      "ps": [
        {
          "t": "丑",
          "g": "丑",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "戌",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸未",
      "k": 1,
      "ps": [
        {
          "t": "申",
          "g": "未",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "寅",
          "g": "丑",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "未",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸未",
      "k": 2,
      "ps": [
        {
          "t": "巳",
          "g": "卯",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "未",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸未",
      "k": 3,
      "ps": [
        {
          "t": "辰",
          "g": "丑",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "辰",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸未",
      "k": 4,
      "ps": [
        {
          "t": "酉",
          "g": "巳",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "丑",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "巳",
          "g": "丑",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "金",
      "gp": [
        {
          "t": "巳",
          "g": "丑",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "巳",
          "e": "金",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "丑",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "voids": "申酉",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "癸未",
      "k": 5,
      "ps": [
        {
          "t": "巳",
          "g": "子",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "戌",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸未",
      "k": 6,
      "ps": [
        {
          "t": "未",
          "g": "丑",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "丑",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸未",
      "k": 7,
      "ps": [
        {
          "t": "卯",
          "g": "申",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "戌",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "戌",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸未",
      "k": 8,
      "ps": [
        {
          "t": "卯",
          "g": "未",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "未",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "申酉",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "癸未",
      "k": 9,
      "ps": [
        {
          "t": "戌",
          "g": "丑",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "戌",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸未",
      "k": 10,
      "ps": [
        {
          "t": "巳",
          "g": "未",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "巳",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸未",
      "k": 11,
      "ps": [
        {
          "t": "巳",
          "g": "午",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "辰",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "申酉",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸酉",
      "k": 0,
      "ps": [
        {
          "t": "丑",
          "g": "丑",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "戌",
          "e": "土",
          "sky": true,
          "earth": true,
          "mask": 3
        },
        {
          "t": "未",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸酉",
      "k": 1,
      "ps": [
        {
          "t": "亥",
          "g": "戌",
          "e": "水",
          "sky": true,
          "earth": true,
          "mask": 3
        },
        {
          "t": "子",
          "g": "亥",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "丑",
          "g": "子",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸酉",
      "k": 2,
      "ps": [
        {
          "t": "丑",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "卯",
          "g": "丑",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "卯",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸酉",
      "k": 3,
      "ps": [
        {
          "t": "辰",
          "g": "丑",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "辰",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "未",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸酉",
      "k": 4,
      "ps": [
        {
          "t": "酉",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "丑",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "金",
      "gp": [
        {
          "t": "巳",
          "g": "丑",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "戌亥",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "癸酉",
      "k": 5,
      "ps": [
        {
          "t": "未",
          "g": "寅",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "未",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "子",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸酉",
      "k": 6,
      "ps": [
        {
          "t": "卯",
          "g": "酉",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "卯",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "酉",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸酉",
      "k": 7,
      "ps": [
        {
          "t": "亥",
          "g": "辰",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "午",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "丑",
          "g": "午",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸酉",
      "k": 8,
      "ps": [
        {
          "t": "巳",
          "g": "酉",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "丑",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "金",
      "gp": [
        {
          "t": "巳",
          "g": "酉",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "丑",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "巳",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "戌亥",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "癸酉",
      "k": 9,
      "ps": [
        {
          "t": "午",
          "g": "酉",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "午",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "子",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸酉",
      "k": 10,
      "ps": [
        {
          "t": "未",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "未",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "巳",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "丑",
          "e": "水",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "卯",
          "g": "巳",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "戌亥",
      "gSky": 2,
      "gBoth": 2
    },
    {
      "day": "癸酉",
      "k": 11,
      "ps": [
        {
          "t": "未",
          "g": "申",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "午",
          "g": "未",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "午",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "戌亥",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸亥",
      "k": 0,
      "ps": [
        {
          "t": "丑",
          "g": "丑",
          "e": "土",
          "sky": true,
          "earth": true,
          "mask": 3
        },
        {
          "t": "戌",
          "g": "戌",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸亥",
      "k": 1,
      "ps": [
        {
          "t": "丑",
          "g": "子",
          "e": "土",
          "sky": true,
          "earth": true,
          "mask": 3
        },
        {
          "t": "寅",
          "g": "丑",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "卯",
          "g": "寅",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸亥",
      "k": 2,
      "ps": [
        {
          "t": "丑",
          "g": "亥",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "卯",
          "g": "丑",
          "e": "木",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "巳",
          "g": "卯",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸亥",
      "k": 3,
      "ps": [
        {
          "t": "辰",
          "g": "丑",
          "e": "土",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "未",
          "g": "辰",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "未",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸亥",
      "k": 4,
      "ps": [
        {
          "t": "酉",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "酉",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        },
        {
          "t": "巳",
          "g": "丑",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        }
      ],
      "group": "金",
      "gp": [
        {
          "t": "巳",
          "g": "丑",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "酉",
          "g": "巳",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "丑",
          "g": "酉",
          "e": "土",
          "sky": true,
          "earth": false,
          "mask": 1
        }
      ],
      "voids": "子丑",
      "gSky": 2,
      "gBoth": 1
    },
    {
      "day": "癸亥",
      "k": 5,
      "ps": [
        {
          "t": "午",
          "g": "丑",
          "e": "火",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "亥",
          "g": "午",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "辰",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸亥",
      "k": 6,
      "ps": [
        {
          "t": "巳",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "巳",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "亥",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸亥",
      "k": 7,
      "ps": [
        {
          "t": "卯",
          "g": "申",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "戌",
          "g": "卯",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "戌",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸亥",
      "k": 8,
      "ps": [
        {
          "t": "未",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "未",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "卯",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "未",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "子丑",
      "gSky": 3,
      "gBoth": 3
    },
    {
      "day": "癸亥",
      "k": 9,
      "ps": [
        {
          "t": "巳",
          "g": "申",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "寅",
          "g": "巳",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "亥",
          "g": "寅",
          "e": "水",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    },
    {
      "day": "癸亥",
      "k": 10,
      "ps": [
        {
          "t": "未",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "巳",
          "g": "未",
          "e": "火",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "卯",
          "g": "巳",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": "木",
      "gp": [
        {
          "t": "亥",
          "g": "丑",
          "e": "水",
          "sky": false,
          "earth": true,
          "mask": 2
        },
        {
          "t": "卯",
          "g": "巳",
          "e": "木",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "未",
          "g": "酉",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "voids": "子丑",
      "gSky": 3,
      "gBoth": 2
    },
    {
      "day": "癸亥",
      "k": 11,
      "ps": [
        {
          "t": "戌",
          "g": "亥",
          "e": "土",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "酉",
          "g": "戌",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        },
        {
          "t": "申",
          "g": "酉",
          "e": "金",
          "sky": false,
          "earth": false,
          "mask": 0
        }
      ],
      "group": null,
      "gp": [],
      "voids": "子丑",
      "gSky": 0,
      "gBoth": 0
    }
  ],
  "stems": [
    "甲",
    "乙",
    "丙",
    "丁",
    "戊",
    "己",
    "庚",
    "辛",
    "壬",
    "癸"
  ],
  "element": [
    "木",
    "火",
    "土",
    "金",
    "水"
  ],
  "textFull": [
    "水土半",
    "金全",
    "火土半",
    "火土半",
    "木全",
    "水土半"
  ],
  "lu": [
    "寅",
    "卯",
    "巳",
    "午",
    "巳",
    "午",
    "申",
    "酉",
    "亥",
    "子"
  ],
  "evil": [
    "甲辰",
    "乙巳",
    "壬申",
    "丙申",
    "丁亥",
    "庚辰",
    "戊戌",
    "癸亥",
    "辛巳",
    "己丑"
  ]
};
function run(x){const {xun,branch,rows,stems,element,textFull,lu,evil}=x,B=branch.map(r=>r.b),e=b=>branch.find(r=>r.b===b).e,m=(v,n)=>(v%n+n)%n,check=[],ck=(n,v)=>{if(!v)throw Error(n);check.push(n)},hist=(arr,f)=>arr.reduce((a,r)=>{const k=f(r);a[k]=(a[k]||0)+1;return a},{});const coverage=xun.map((r,i)=>({start:r.start,lonely:r.lonely,central:r.center,source:textFull[i],missing:element.map(E=>({e:E,n:[...r.lonely].filter(b=>e(b)===E).length,total:branch.filter(z=>z.e===E).length})).filter(z=>z.n).map(z=>({...z,fraction:z.n/z.total,category:z.n===z.total?"全":"半"}))}));const transitions=[{season:"休囚死",initial:3,neutral:3,support:7,attack:0,both:null},{season:"旺相",initial:7,neutral:7,support:10,attack:3,both:null}];const stage=coverage.flatMap(r=>r.missing.flatMap(z=>element.map(season=>{const diff=m(element.indexOf(z.e)-element.indexOf(season),5);const rank=["旺","相","死","囚","休"][diff];return {xun:r.start,e:z.e,source:z.category,fraction:z.fraction,season,rank,initial:diff<=1?7:3}})));const byCoverage=hist(stage,z=>z.source+"/"+z.initial);const days=Array.from({length:60},(_,i)=>{const s=stems[i%10],b=B[i%12],V=xun[Math.floor(i/10)].lonely,selected=[...V].find(z=>B.indexOf(z)%2===i%2);return {day:s+b,V,selected,lu:lu[i%10],luVoid:V.includes(lu[i%10]),luSelected:selected===lu[i%10]}});const lookup=new Map(days.map(r=>[r.day,r]));const masks=rows.map(r=>{const sel=lookup.get(r.day).selected,project=p=>(p.sky&&p.t===sel?1:0)+(p.earth&&p.g===sel?2:0),p=r.ps.map(project),g=r.gp.map(project);return {day:r.day,k:r.k,selected:sel,before:r.ps.map(z=>z.mask),after:p,group:r.group,gBefore:r.gp.map(z=>z.mask),gAfter:g,afterCount:g.filter(z=>z===0).length}});const slot=masks.flatMap(r=>r.after.map((a,i)=>({a,b:r.before[i]}))),groups=masks.filter(r=>r.group),maskStats={old:hist(slot,z=>z.b),parity:hist(slot,z=>z.a),changed:slot.filter(z=>z.a!==z.b).length,groups:hist(groups,z=>z.afterCount),groupsChanged:groups.filter(z=>z.gAfter.filter(x=>x===0).length!==z.gBefore.filter(x=>x===0).length).length};const six=xun.map(r=>({start:r.start,days:days.filter(z=>z.V===r.lonely).map(z=>z.selected)}));const l=days.filter(r=>r.luVoid),lp=days.filter(r=>r.luSelected);const roleException={day:"壬申",lodging:"亥",skyAddress:"亥",V:lookup.get("壬申").V,lodgingAsDayStem:"not void",skyAsLu:"true void",sameAddress:true};const parityEx=oldPlaceholder=>oldPlaceholder;ck("six xun from frozen result",coverage.length===6);ck("two full and four mixed xun",coverage.filter(r=>r.missing.length===1&&r.missing[0].category==="全").length===2);ck("soil half label is one of four not literal 1/2",coverage.flatMap(r=>r.missing).filter(z=>z.e==="土").every(z=>z.fraction===.25&&z.category==="半"));ck("non-soil mixed half exactly 1/2",coverage.flatMap(r=>r.missing).filter(z=>z.e!=="土"&&z.category==="半").every(z=>z.fraction===.5));ck("both source classes include seasonal true and half",["全","半"].every(s=>[3,7].every(v=>byCoverage[s+"/"+v]>0)));ck("50 conditional season inputs",stage.length===50);ck("support and attack exclusive mapping",transitions[0].support===7&&transitions[1].support===10&&transitions[0].attack===0&&transitions[1].attack===3);ck("both support attack left unresolved",transitions.every(z=>z.both===null));ck("polarity one branch per day",days.every(z=>z.V.includes(z.selected))&&days.length===60);ck("each pair 5+5",six.every(r=>new Set(r.days).size===2&&r.days.filter(z=>z===r.days[0]).length===5));ck("parity mask only removes bits",slot.every(z=>(z.a&z.b)===z.a));ck("lu void ten exact",l.length===10&&evil.every(s=>l.some(z=>z.day===s)));ck("day-stem exception source anchor",roleException.V.includes("亥"));return {scope:"Separate Wuxing Dayi coverage from Tan Yuan seasonal status. Five season-owner inputs are conditional, not historical date reconstruction. Strength tenths are textual quantities, not probability. Both support/attack precedence unspecified. Polarity restriction on both masks is counterfactual; text does not establish both-layer use. Lu comparison nominal dates and old table; no divination claims.",coverage,stage,byCoverage,transitions,days,six,maskStats,masks,luVoid:l,luParity:lp,roleException,checks:check}}
console.log(JSON.stringify(run(input),null,2));
