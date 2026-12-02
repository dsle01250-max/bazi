# GZ465 冬至完整月序与时元可识别性
2026-12-02；前驱 c70458ea984648482e742d4c18d933083f304457。
## 原典及外部约束
实查宋辽金元朔闰异同表 https://www.chengxua.com/lishi/LiaoJinYuan_calendars_simp.html L3953–3967、3986–3999、4035–4049：宋1184无闰、金八月朔差一天；1186闰七月8/17、1189闰五月6/16（儒略）。非独立颁历原件，编算来源独立性未核。1184年1/15是1183农历年度月，输入首冬至以前未完整覆盖；初步以1184无闰排除额外无中气属错误，已修正，不能计第二反例。
实查唐贾公彦《周礼注疏》卷26 https://www.zggdwx.com/zhoulizhushu/26.html 及南宋《玉海》卷12 https://zh.wikisource.org/zh-hans/玉海_(四庫全書本)/卷012 L164：“中气在朔则前月闰”；支持民日归属语义，但非精确颁历原术和普遍必要充分条件。另宋史77四库本 https://zh.wikisource.org/zh-hans/宋史_(四庫全書本)/卷077 中气去经朔、再定其朔内无中气；区分经朔与定朔。明《图书编》25同类解释为后出证据不倒推。
## 月序完整化
重用GZ464已存实际输出O；冬至所在月为十一月，按相邻冬至月索引差为12/13；13时首个无中气者重复前月号，12不置闰。此为竞争算法非已证淳熙具体原术。6完整区间×3模型，1186 A闰八、B/C闰七，1189三者闰五；全部合法12/13，B/C尚不可辨。1184-1-15前段不足不判。历史朔闰表1186此前已用，不叫盲测；1189共同验证无判别力。
## 早期D→H证据重审
实际检索敦煌/阎东叟无新可核独立日时例。仓库search_commits时干返回默认分支旧Claude材料（纪时、四柱、命宫等），D→H检索空，未完成研究分支全路径去重；不可称新发现。五行大义卷二识典电子本 https://www.shidianguji.com/book/CADAL01025957/chapter/1l3dfs54eqsdl 及 https://www.shidianguji.com/book/7471275350006169615/chapter/1l02f6sbjol60 录“冬夏二至后，得甲巳之日，夜半起甲子”，甲巳应否甲己待版本核验。台湾藏上海文明书局本扫描 https://upload.wikimedia.org/wikipedia/commons/d/d2/NTL-9900007914_%E4%BA%94%E8%A1%8C%E5%A4%A7%E7%BE%A9.pdf#page=38 ，web截图第37页(零基)失败，文件过大49MB，未冒称原影核。原著隋，现存版本后出。条件性按甲己解释，时元是起点；若假设12时辰连续60循环，则日间进12≡2；只约束甲己日子时甲，线性族aD+b mod10有a=0/2/4/6/8五种，只有a=2满足日进2连续条件。该条件尚未从早期独立实例如实证实；五行大义不是1059前普适出生时干独立样本。新唐书历志上 https://www.shidianguji.com/zh/book/LS0017/chapter/LS0017_32 有命辰起子半，证明该历术子半时间标签，与日干时干递推分开。五行精纪现存电子例甲己日丙寅丁卯、乙庚日丙子戊寅属后出见证，未核早期归属，不能作为1059前独立证据。
## 实际V8执行
输入O为研究整理/GZ464_定注朔干名与中气地址消融_chatgpt.md的JSON。
```js
function run(o){
let cycles=[];
for(let mode=0;mode<3;mode++){
 const ws=o.rows.map((x,i)=>({i,date:x.date,year:x.sets[mode].find(s=>s.endsWith(":0"))?.split(":")[0]})).filter(x=>x.year);
 for(let k=0;k<ws.length-1;k++){
  const a=ws[k],b=ws[k+1],n=b.i-a.i,empty=o.rows.slice(a.i,b.i).map((x,j)=>({j,date:x.date,no:x.leap[mode]})).filter(x=>x.no);
  const leap=n===13?empty[0]?.j:null;let month=11,labels=[];
  for(let j=0;j<n;j++){if(j>0&&j!==leap)month=month%12+1;labels.push({date:o.rows[a.i+j].date,month,leap:j===leap});}
  cycles.push({mode,year:a.year,start:a.date,end:b.date,n,empty,leap:labels.find(x=>x.leap)??null,labels});
 }
}
const hist=[["1186-8-17",7],["1189-6-16",5]];
const check=[0,1,2].map(mode=>({mode,complete:cycles.filter(x=>x.mode===mode).length,leapMatches:hist.map(([date,month])=>({date,month,found:cycles.find(x=>x.mode===mode&&x.leap?.date===date)?.leap??null})),invalid:cycles.filter(x=>x.mode===mode&&((x.n!==12&&x.n!==13)||(x.n===13&&x.leap===null))).length}));
const stems=[];for(let a=0;a<10;a++)for(let b=0;b<10;b++){let match=a*0+b===0&&(a*5+b)%10===0;let seq=Array.from({length:10},(_,d)=>(a*d+b)%10),continuous=seq.every((v,d)=>(seq[(d+1)%10]-v+10)%10===2);if(match)stems.push({a,b,continuous,seq})}
return {cycles,check,stems};
}
console.log(JSON.stringify(run(O),null,2))
```
## 实际输出
```json
{
 "cycles": [
  {
   "mode": 0,
   "year": "1185",
   "start": "1184-12-5",
   "end": "1185-11-24",
   "n": 12,
   "empty": [],
   "leap": null,
   "labels": [
    {
     "date": "1184-12-5",
     "month": 11,
     "leap": false
    },
    {
     "date": "1185-1-4",
     "month": 12,
     "leap": false
    },
    {
     "date": "1185-2-2",
     "month": 1,
     "leap": false
    },
    {
     "date": "1185-3-4",
     "month": 2,
     "leap": false
    },
    {
     "date": "1185-4-2",
     "month": 3,
     "leap": false
    },
    {
     "date": "1185-5-2",
     "month": 4,
     "leap": false
    },
    {
     "date": "1185-5-31",
     "month": 5,
     "leap": false
    },
    {
     "date": "1185-6-29",
     "month": 6,
     "leap": false
    },
    {
     "date": "1185-7-29",
     "month": 7,
     "leap": false
    },
    {
     "date": "1185-8-27",
     "month": 8,
     "leap": false
    },
    {
     "date": "1185-9-26",
     "month": 9,
     "leap": false
    },
    {
     "date": "1185-10-25",
     "month": 10,
     "leap": false
    }
   ]
  },
  {
   "mode": 0,
   "year": "1186",
   "start": "1185-11-24",
   "end": "1186-12-13",
   "n": 13,
   "empty": [
    {
     "j": 10,
     "date": "1186-9-15",
     "no": true
    }
   ],
   "leap": {
    "date": "1186-9-15",
    "month": 8,
    "leap": true
   },
   "labels": [
    {
     "date": "1185-11-24",
     "month": 11,
     "leap": false
    },
    {
     "date": "1185-12-24",
     "month": 12,
     "leap": false
    },
    {
     "date": "1186-1-23",
     "month": 1,
     "leap": false
    },
    {
     "date": "1186-2-21",
     "month": 2,
     "leap": false
    },
    {
     "date": "1186-3-23",
     "month": 3,
     "leap": false
    },
    {
     "date": "1186-4-21",
     "month": 4,
     "leap": false
    },
    {
     "date": "1186-5-21",
     "month": 5,
     "leap": false
    },
    {
     "date": "1186-6-19",
     "month": 6,
     "leap": false
    },
    {
     "date": "1186-7-18",
     "month": 7,
     "leap": false
    },
    {
     "date": "1186-8-17",
     "month": 8,
     "leap": false
    },
    {
     "date": "1186-9-15",
     "month": 8,
     "leap": true
    },
    {
     "date": "1186-10-14",
     "month": 9,
     "leap": false
    },
    {
     "date": "1186-11-13",
     "month": 10,
     "leap": false
    }
   ]
  },
  {
   "mode": 0,
   "year": "1187",
   "start": "1186-12-13",
   "end": "1187-12-2",
   "n": 12,
   "empty": [],
   "leap": null,
   "labels": [
    {
     "date": "1186-12-13",
     "month": 11,
     "leap": false
    },
    {
     "date": "1187-1-12",
     "month": 12,
     "leap": false
    },
    {
     "date": "1187-2-10",
     "month": 1,
     "leap": false
    },
    {
     "date": "1187-3-12",
     "month": 2,
     "leap": false
    },
    {
     "date": "1187-4-11",
     "month": 3,
     "leap": false
    },
    {
     "date": "1187-5-10",
     "month": 4,
     "leap": false
    },
    {
     "date": "1187-6-9",
     "month": 5,
     "leap": false
    },
    {
     "date": "1187-7-8",
     "month": 6,
     "leap": false
    },
    {
     "date": "1187-8-6",
     "month": 7,
     "leap": false
    },
    {
     "date": "1187-9-5",
     "month": 8,
     "leap": false
    },
    {
     "date": "1187-10-4",
     "month": 9,
     "leap": false
    },
    {
     "date": "1187-11-2",
     "month": 10,
     "leap": false
    }
   ]
  },
  {
   "mode": 0,
   "year": "1188",
   "start": "1187-12-2",
   "end": "1188-11-20",
   "n": 12,
   "empty": [],
   "leap": null,
   "labels": [
    {
     "date": "1187-12-2",
     "month": 11,
     "leap": false
    },
    {
     "date": "1188-1-1",
     "month": 12,
     "leap": false
    },
    {
     "date": "1188-1-30",
     "month": 1,
     "leap": false
    },
    {
     "date": "1188-2-29",
     "month": 2,
     "leap": false
    },
    {
     "date": "1188-3-30",
     "month": 3,
     "leap": false
    },
    {
     "date": "1188-4-29",
     "month": 4,
     "leap": false
    },
    {
     "date": "1188-5-28",
     "month": 5,
     "leap": false
    },
    {
     "date": "1188-6-27",
     "month": 6,
     "leap": false
    },
    {
     "date": "1188-7-26",
     "month": 7,
     "leap": false
    },
    {
     "date": "1188-8-24",
     "month": 8,
     "leap": false
    },
    {
     "date": "1188-9-23",
     "month": 9,
     "leap": false
    },
    {
     "date": "1188-10-22",
     "month": 10,
     "leap": false
    }
   ]
  },
  {
   "mode": 0,
   "year": "1189",
   "start": "1188-11-20",
   "end": "1189-12-10",
   "n": 13,
   "empty": [
    {
     "j": 7,
     "date": "1189-6-16",
     "no": true
    }
   ],
   "leap": {
    "date": "1189-6-16",
    "month": 5,
    "leap": true
   },
   "labels": [
    {
     "date": "1188-11-20",
     "month": 11,
     "leap": false
    },
    {
     "date": "1188-12-20",
     "month": 12,
     "leap": false
    },
    {
     "date": "1189-1-19",
     "month": 1,
     "leap": false
    },
    {
     "date": "1189-2-17",
     "month": 2,
     "leap": false
    },
    {
     "date": "1189-3-19",
     "month": 3,
     "leap": false
    },
    {
     "date": "1189-4-18",
     "month": 4,
     "leap": false
    },
    {
     "date": "1189-5-17",
     "month": 5,
     "leap": false
    },
    {
     "date": "1189-6-16",
     "month": 5,
     "leap": true
    },
    {
     "date": "1189-7-15",
     "month": 6,
     "leap": false
    },
    {
     "date": "1189-8-14",
     "month": 7,
     "leap": false
    },
    {
     "date": "1189-9-12",
     "month": 8,
     "leap": false
    },
    {
     "date": "1189-10-12",
     "month": 9,
     "leap": false
    },
    {
     "date": "1189-11-10",
     "month": 10,
     "leap": false
    }
   ]
  },
  {
   "mode": 0,
   "year": "1190",
   "start": "1189-12-10",
   "end": "1190-11-29",
   "n": 12,
   "empty": [],
   "leap": null,
   "labels": [
    {
     "date": "1189-12-10",
     "month": 11,
     "leap": false
    },
    {
     "date": "1190-1-8",
     "month": 12,
     "leap": false
    },
    {
     "date": "1190-2-7",
     "month": 1,
     "leap": false
    },
    {
     "date": "1190-3-8",
     "month": 2,
     "leap": false
    },
    {
     "date": "1190-4-7",
     "month": 3,
     "leap": false
    },
    {
     "date": "1190-5-6",
     "month": 4,
     "leap": false
    },
    {
     "date": "1190-6-5",
     "month": 5,
     "leap": false
    },
    {
     "date": "1190-7-5",
     "month": 6,
     "leap": false
    },
    {
     "date": "1190-8-3",
     "month": 7,
     "leap": false
    },
    {
     "date": "1190-9-2",
     "month": 8,
     "leap": false
    },
    {
     "date": "1190-10-1",
     "month": 9,
     "leap": false
    },
    {
     "date": "1190-10-31",
     "month": 10,
     "leap": false
    }
   ]
  },
  {
   "mode": 1,
   "year": "1185",
   "start": "1184-12-5",
   "end": "1185-11-24",
   "n": 12,
   "empty": [],
   "leap": null,
   "labels": [
    {
     "date": "1184-12-5",
     "month": 11,
     "leap": false
    },
    {
     "date": "1185-1-4",
     "month": 12,
     "leap": false
    },
    {
     "date": "1185-2-2",
     "month": 1,
     "leap": false
    },
    {
     "date": "1185-3-4",
     "month": 2,
     "leap": false
    },
    {
     "date": "1185-4-2",
     "month": 3,
     "leap": false
    },
    {
     "date": "1185-5-2",
     "month": 4,
     "leap": false
    },
    {
     "date": "1185-5-31",
     "month": 5,
     "leap": false
    },
    {
     "date": "1185-6-29",
     "month": 6,
     "leap": false
    },
    {
     "date": "1185-7-29",
     "month": 7,
     "leap": false
    },
    {
     "date": "1185-8-27",
     "month": 8,
     "leap": false
    },
    {
     "date": "1185-9-26",
     "month": 9,
     "leap": false
    },
    {
     "date": "1185-10-25",
     "month": 10,
     "leap": false
    }
   ]
  },
  {
   "mode": 1,
   "year": "1186",
   "start": "1185-11-24",
   "end": "1186-12-13",
   "n": 13,
   "empty": [
    {
     "j": 9,
     "date": "1186-8-17",
     "no": true
    }
   ],
   "leap": {
    "date": "1186-8-17",
    "month": 7,
    "leap": true
   },
   "labels": [
    {
     "date": "1185-11-24",
     "month": 11,
     "leap": false
    },
    {
     "date": "1185-12-24",
     "month": 12,
     "leap": false
    },
    {
     "date": "1186-1-23",
     "month": 1,
     "leap": false
    },
    {
     "date": "1186-2-21",
     "month": 2,
     "leap": false
    },
    {
     "date": "1186-3-23",
     "month": 3,
     "leap": false
    },
    {
     "date": "1186-4-21",
     "month": 4,
     "leap": false
    },
    {
     "date": "1186-5-21",
     "month": 5,
     "leap": false
    },
    {
     "date": "1186-6-19",
     "month": 6,
     "leap": false
    },
    {
     "date": "1186-7-18",
     "month": 7,
     "leap": false
    },
    {
     "date": "1186-8-17",
     "month": 7,
     "leap": true
    },
    {
     "date": "1186-9-15",
     "month": 8,
     "leap": false
    },
    {
     "date": "1186-10-14",
     "month": 9,
     "leap": false
    },
    {
     "date": "1186-11-13",
     "month": 10,
     "leap": false
    }
   ]
  },
  {
   "mode": 1,
   "year": "1187",
   "start": "1186-12-13",
   "end": "1187-12-2",
   "n": 12,
   "empty": [],
   "leap": null,
   "labels": [
    {
     "date": "1186-12-13",
     "month": 11,
     "leap": false
    },
    {
     "date": "1187-1-12",
     "month": 12,
     "leap": false
    },
    {
     "date": "1187-2-10",
     "month": 1,
     "leap": false
    },
    {
     "date": "1187-3-12",
     "month": 2,
     "leap": false
    },
    {
     "date": "1187-4-11",
     "month": 3,
     "leap": false
    },
    {
     "date": "1187-5-10",
     "month": 4,
     "leap": false
    },
    {
     "date": "1187-6-9",
     "month": 5,
     "leap": false
    },
    {
     "date": "1187-7-8",
     "month": 6,
     "leap": false
    },
    {
     "date": "1187-8-6",
     "month": 7,
     "leap": false
    },
    {
     "date": "1187-9-5",
     "month": 8,
     "leap": false
    },
    {
     "date": "1187-10-4",
     "month": 9,
     "leap": false
    },
    {
     "date": "1187-11-2",
     "month": 10,
     "leap": false
    }
   ]
  },
  {
   "mode": 1,
   "year": "1188",
   "start": "1187-12-2",
   "end": "1188-11-20",
   "n": 12,
   "empty": [],
   "leap": null,
   "labels": [
    {
     "date": "1187-12-2",
     "month": 11,
     "leap": false
    },
    {
     "date": "1188-1-1",
     "month": 12,
     "leap": false
    },
    {
     "date": "1188-1-30",
     "month": 1,
     "leap": false
    },
    {
     "date": "1188-2-29",
     "month": 2,
     "leap": false
    },
    {
     "date": "1188-3-30",
     "month": 3,
     "leap": false
    },
    {
     "date": "1188-4-29",
     "month": 4,
     "leap": false
    },
    {
     "date": "1188-5-28",
     "month": 5,
     "leap": false
    },
    {
     "date": "1188-6-27",
     "month": 6,
     "leap": false
    },
    {
     "date": "1188-7-26",
     "month": 7,
     "leap": false
    },
    {
     "date": "1188-8-24",
     "month": 8,
     "leap": false
    },
    {
     "date": "1188-9-23",
     "month": 9,
     "leap": false
    },
    {
     "date": "1188-10-22",
     "month": 10,
     "leap": false
    }
   ]
  },
  {
   "mode": 1,
   "year": "1189",
   "start": "1188-11-20",
   "end": "1189-12-10",
   "n": 13,
   "empty": [
    {
     "j": 7,
     "date": "1189-6-16",
     "no": true
    }
   ],
   "leap": {
    "date": "1189-6-16",
    "month": 5,
    "leap": true
   },
   "labels": [
    {
     "date": "1188-11-20",
     "month": 11,
     "leap": false
    },
    {
     "date": "1188-12-20",
     "month": 12,
     "leap": false
    },
    {
     "date": "1189-1-19",
     "month": 1,
     "leap": false
    },
    {
     "date": "1189-2-17",
     "month": 2,
     "leap": false
    },
    {
     "date": "1189-3-19",
     "month": 3,
     "leap": false
    },
    {
     "date": "1189-4-18",
     "month": 4,
     "leap": false
    },
    {
     "date": "1189-5-17",
     "month": 5,
     "leap": false
    },
    {
     "date": "1189-6-16",
     "month": 5,
     "leap": true
    },
    {
     "date": "1189-7-15",
     "month": 6,
     "leap": false
    },
    {
     "date": "1189-8-14",
     "month": 7,
     "leap": false
    },
    {
     "date": "1189-9-12",
     "month": 8,
     "leap": false
    },
    {
     "date": "1189-10-12",
     "month": 9,
     "leap": false
    },
    {
     "date": "1189-11-10",
     "month": 10,
     "leap": false
    }
   ]
  },
  {
   "mode": 1,
   "year": "1190",
   "start": "1189-12-10",
   "end": "1190-11-29",
   "n": 12,
   "empty": [],
   "leap": null,
   "labels": [
    {
     "date": "1189-12-10",
     "month": 11,
     "leap": false
    },
    {
     "date": "1190-1-8",
     "month": 12,
     "leap": false
    },
    {
     "date": "1190-2-7",
     "month": 1,
     "leap": false
    },
    {
     "date": "1190-3-8",
     "month": 2,
     "leap": false
    },
    {
     "date": "1190-4-7",
     "month": 3,
     "leap": false
    },
    {
     "date": "1190-5-6",
     "month": 4,
     "leap": false
    },
    {
     "date": "1190-6-5",
     "month": 5,
     "leap": false
    },
    {
     "date": "1190-7-5",
     "month": 6,
     "leap": false
    },
    {
     "date": "1190-8-3",
     "month": 7,
     "leap": false
    },
    {
     "date": "1190-9-2",
     "month": 8,
     "leap": false
    },
    {
     "date": "1190-10-1",
     "month": 9,
     "leap": false
    },
    {
     "date": "1190-10-31",
     "month": 10,
     "leap": false
    }
   ]
  },
  {
   "mode": 2,
   "year": "1185",
   "start": "1184-12-5",
   "end": "1185-11-24",
   "n": 12,
   "empty": [],
   "leap": null,
   "labels": [
    {
     "date": "1184-12-5",
     "month": 11,
     "leap": false
    },
    {
     "date": "1185-1-4",
     "month": 12,
     "leap": false
    },
    {
     "date": "1185-2-2",
     "month": 1,
     "leap": false
    },
    {
     "date": "1185-3-4",
     "month": 2,
     "leap": false
    },
    {
     "date": "1185-4-2",
     "month": 3,
     "leap": false
    },
    {
     "date": "1185-5-2",
     "month": 4,
     "leap": false
    },
    {
     "date": "1185-5-31",
     "month": 5,
     "leap": false
    },
    {
     "date": "1185-6-29",
     "month": 6,
     "leap": false
    },
    {
     "date": "1185-7-29",
     "month": 7,
     "leap": false
    },
    {
     "date": "1185-8-27",
     "month": 8,
     "leap": false
    },
    {
     "date": "1185-9-26",
     "month": 9,
     "leap": false
    },
    {
     "date": "1185-10-25",
     "month": 10,
     "leap": false
    }
   ]
  },
  {
   "mode": 2,
   "year": "1186",
   "start": "1185-11-24",
   "end": "1186-12-13",
   "n": 13,
   "empty": [
    {
     "j": 9,
     "date": "1186-8-17",
     "no": true
    }
   ],
   "leap": {
    "date": "1186-8-17",
    "month": 7,
    "leap": true
   },
   "labels": [
    {
     "date": "1185-11-24",
     "month": 11,
     "leap": false
    },
    {
     "date": "1185-12-24",
     "month": 12,
     "leap": false
    },
    {
     "date": "1186-1-23",
     "month": 1,
     "leap": false
    },
    {
     "date": "1186-2-21",
     "month": 2,
     "leap": false
    },
    {
     "date": "1186-3-23",
     "month": 3,
     "leap": false
    },
    {
     "date": "1186-4-21",
     "month": 4,
     "leap": false
    },
    {
     "date": "1186-5-21",
     "month": 5,
     "leap": false
    },
    {
     "date": "1186-6-19",
     "month": 6,
     "leap": false
    },
    {
     "date": "1186-7-18",
     "month": 7,
     "leap": false
    },
    {
     "date": "1186-8-17",
     "month": 7,
     "leap": true
    },
    {
     "date": "1186-9-15",
     "month": 8,
     "leap": false
    },
    {
     "date": "1186-10-14",
     "month": 9,
     "leap": false
    },
    {
     "date": "1186-11-13",
     "month": 10,
     "leap": false
    }
   ]
  },
  {
   "mode": 2,
   "year": "1187",
   "start": "1186-12-13",
   "end": "1187-12-2",
   "n": 12,
   "empty": [],
   "leap": null,
   "labels": [
    {
     "date": "1186-12-13",
     "month": 11,
     "leap": false
    },
    {
     "date": "1187-1-12",
     "month": 12,
     "leap": false
    },
    {
     "date": "1187-2-10",
     "month": 1,
     "leap": false
    },
    {
     "date": "1187-3-12",
     "month": 2,
     "leap": false
    },
    {
     "date": "1187-4-11",
     "month": 3,
     "leap": false
    },
    {
     "date": "1187-5-10",
     "month": 4,
     "leap": false
    },
    {
     "date": "1187-6-9",
     "month": 5,
     "leap": false
    },
    {
     "date": "1187-7-8",
     "month": 6,
     "leap": false
    },
    {
     "date": "1187-8-6",
     "month": 7,
     "leap": false
    },
    {
     "date": "1187-9-5",
     "month": 8,
     "leap": false
    },
    {
     "date": "1187-10-4",
     "month": 9,
     "leap": false
    },
    {
     "date": "1187-11-2",
     "month": 10,
     "leap": false
    }
   ]
  },
  {
   "mode": 2,
   "year": "1188",
   "start": "1187-12-2",
   "end": "1188-11-20",
   "n": 12,
   "empty": [],
   "leap": null,
   "labels": [
    {
     "date": "1187-12-2",
     "month": 11,
     "leap": false
    },
    {
     "date": "1188-1-1",
     "month": 12,
     "leap": false
    },
    {
     "date": "1188-1-30",
     "month": 1,
     "leap": false
    },
    {
     "date": "1188-2-29",
     "month": 2,
     "leap": false
    },
    {
     "date": "1188-3-30",
     "month": 3,
     "leap": false
    },
    {
     "date": "1188-4-29",
     "month": 4,
     "leap": false
    },
    {
     "date": "1188-5-28",
     "month": 5,
     "leap": false
    },
    {
     "date": "1188-6-27",
     "month": 6,
     "leap": false
    },
    {
     "date": "1188-7-26",
     "month": 7,
     "leap": false
    },
    {
     "date": "1188-8-24",
     "month": 8,
     "leap": false
    },
    {
     "date": "1188-9-23",
     "month": 9,
     "leap": false
    },
    {
     "date": "1188-10-22",
     "month": 10,
     "leap": false
    }
   ]
  },
  {
   "mode": 2,
   "year": "1189",
   "start": "1188-11-20",
   "end": "1189-12-10",
   "n": 13,
   "empty": [
    {
     "j": 7,
     "date": "1189-6-16",
     "no": true
    }
   ],
   "leap": {
    "date": "1189-6-16",
    "month": 5,
    "leap": true
   },
   "labels": [
    {
     "date": "1188-11-20",
     "month": 11,
     "leap": false
    },
    {
     "date": "1188-12-20",
     "month": 12,
     "leap": false
    },
    {
     "date": "1189-1-19",
     "month": 1,
     "leap": false
    },
    {
     "date": "1189-2-17",
     "month": 2,
     "leap": false
    },
    {
     "date": "1189-3-19",
     "month": 3,
     "leap": false
    },
    {
     "date": "1189-4-18",
     "month": 4,
     "leap": false
    },
    {
     "date": "1189-5-17",
     "month": 5,
     "leap": false
    },
    {
     "date": "1189-6-16",
     "month": 5,
     "leap": true
    },
    {
     "date": "1189-7-15",
     "month": 6,
     "leap": false
    },
    {
     "date": "1189-8-14",
     "month": 7,
     "leap": false
    },
    {
     "date": "1189-9-12",
     "month": 8,
     "leap": false
    },
    {
     "date": "1189-10-12",
     "month": 9,
     "leap": false
    },
    {
     "date": "1189-11-10",
     "month": 10,
     "leap": false
    }
   ]
  },
  {
   "mode": 2,
   "year": "1190",
   "start": "1189-12-10",
   "end": "1190-11-29",
   "n": 12,
   "empty": [],
   "leap": null,
   "labels": [
    {
     "date": "1189-12-10",
     "month": 11,
     "leap": false
    },
    {
     "date": "1190-1-8",
     "month": 12,
     "leap": false
    },
    {
     "date": "1190-2-7",
     "month": 1,
     "leap": false
    },
    {
     "date": "1190-3-8",
     "month": 2,
     "leap": false
    },
    {
     "date": "1190-4-7",
     "month": 3,
     "leap": false
    },
    {
     "date": "1190-5-6",
     "month": 4,
     "leap": false
    },
    {
     "date": "1190-6-5",
     "month": 5,
     "leap": false
    },
    {
     "date": "1190-7-5",
     "month": 6,
     "leap": false
    },
    {
     "date": "1190-8-3",
     "month": 7,
     "leap": false
    },
    {
     "date": "1190-9-2",
     "month": 8,
     "leap": false
    },
    {
     "date": "1190-10-1",
     "month": 9,
     "leap": false
    },
    {
     "date": "1190-10-31",
     "month": 10,
     "leap": false
    }
   ]
  }
 ],
 "check": [
  {
   "mode": 0,
   "complete": 6,
   "leapMatches": [
    {
     "date": "1186-8-17",
     "month": 7,
     "found": null
    },
    {
     "date": "1189-6-16",
     "month": 5,
     "found": {
      "date": "1189-6-16",
      "month": 5,
      "leap": true
     }
    }
   ],
   "invalid": 0
  },
  {
   "mode": 1,
   "complete": 6,
   "leapMatches": [
    {
     "date": "1186-8-17",
     "month": 7,
     "found": {
      "date": "1186-8-17",
      "month": 7,
      "leap": true
     }
    },
    {
     "date": "1189-6-16",
     "month": 5,
     "found": {
      "date": "1189-6-16",
      "month": 5,
      "leap": true
     }
    }
   ],
   "invalid": 0
  },
  {
   "mode": 2,
   "complete": 6,
   "leapMatches": [
    {
     "date": "1186-8-17",
     "month": 7,
     "found": {
      "date": "1186-8-17",
      "month": 7,
      "leap": true
     }
    },
    {
     "date": "1189-6-16",
     "month": 5,
     "found": {
      "date": "1189-6-16",
      "month": 5,
      "leap": true
     }
    }
   ],
   "invalid": 0
  }
 ],
 "stems": [
  {
   "a": 0,
   "b": 0,
   "continuous": false,
   "seq": [
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0
   ]
  },
  {
   "a": 2,
   "b": 0,
   "continuous": true,
   "seq": [
    0,
    2,
    4,
    6,
    8,
    0,
    2,
    4,
    6,
    8
   ]
  },
  {
   "a": 4,
   "b": 0,
   "continuous": false,
   "seq": [
    0,
    4,
    8,
    2,
    6,
    0,
    4,
    8,
    2,
    6
   ]
  },
  {
   "a": 6,
   "b": 0,
   "continuous": false,
   "seq": [
    0,
    6,
    2,
    8,
    4,
    0,
    6,
    2,
    8,
    4
   ]
  },
  {
   "a": 8,
   "b": 0,
   "continuous": false,
   "seq": [
    0,
    8,
    6,
    4,
    2,
    0,
    8,
    6,
    4,
    2
   ]
  }
 ]
}
```
状态日志增量合并；根状态及research-log先前读取空未覆盖；原影、历史颁历、真实1059前D→H输入输出、历元独立核验及旧缺口仍OPEN，CLI/CI/P1–P8 NOT_RUN，E4不升格/E5 OPEN，main/master冻结。