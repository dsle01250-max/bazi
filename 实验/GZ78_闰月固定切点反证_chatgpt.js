// GZ78; run with Node. Dates transcribed from HKO annual tables; no event-time assumption on cut day.
const samples=[
  {
    "y": 1987,
    "m": 6,
    "len": 29,
    "cut": 14,
    "start": "1987-07-26",
    "end": "1987-08-23",
    "term": "1987-08-08",
    "prev": "1987-07-23",
    "next": "1987-08-24"
  },
  {
    "y": 2009,
    "m": 5,
    "len": 29,
    "cut": 15,
    "start": "2009-06-23",
    "end": "2009-07-21",
    "term": "2009-07-07",
    "prev": "2009-06-21",
    "next": "2009-07-23"
  },
  {
    "y": 2012,
    "m": 4,
    "len": 29,
    "cut": 16,
    "start": "2012-05-21",
    "end": "2012-06-18",
    "term": "2012-06-05",
    "prev": "2012-05-20",
    "next": "2012-06-21"
  },
  {
    "y": 2017,
    "m": 6,
    "len": 30,
    "cut": 16,
    "start": "2017-07-23",
    "end": "2017-08-21",
    "term": "2017-08-07",
    "prev": "2017-07-22",
    "next": "2017-08-23"
  },
  {
    "y": 2020,
    "m": 4,
    "len": 29,
    "cut": 14,
    "start": "2020-05-23",
    "end": "2020-06-20",
    "term": "2020-06-05",
    "prev": "2020-05-20",
    "next": "2020-06-21"
  },
  {
    "y": 2023,
    "m": 2,
    "len": 29,
    "cut": 15,
    "start": "2023-03-22",
    "end": "2023-04-19",
    "term": "2023-04-05",
    "prev": "2023-03-21",
    "next": "2023-04-20"
  }
];
function calc(samples){const mod=x=>(x%12+12)%12;let rows=[],tot={A:{raw:0,next:0,s15:0,s16:0},C:{raw:0,next:0,s15:0,s16:0},N:0};for(const {y,m,len,cut,start,end,term,prev,next} of samples){const day=(a,b)=>Math.round((Date.parse(b)-Date.parse(a))/86400000);if(day(start,end)+1!==len||day(start,term)+1!==cut||!(prev<start&&end<next))throw Error("date "+y);let A={raw:0,next:0,s15:0,s16:0},C={...A},N=0;for(let d=1;d<=len;d++){if(d===cut)continue;let j=m-1+ +(d>cut),q=m-1;for(let h=0;h<12;h++){N++;for(let [k,n] of Object.entries({raw:m-1,next:m,s15:m-1+ +(d>=15),s16:m-1+ +(d>=16)})){let P=mod(2+n+h);A[k]+= +(mod(14-j-h+P)===4);C[k]+= +(mod(14-q-h+P)===4)}}}rows.push({y,N,A,C});tot.N+=N;for(const k in A){tot.A[k]+=A[k];tot.C[k]+=C[k]}}return {rows,tot}}
console.log(JSON.stringify(calc(samples),null,2));
