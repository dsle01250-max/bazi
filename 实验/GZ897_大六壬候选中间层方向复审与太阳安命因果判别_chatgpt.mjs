// GZ897 direction/sufficiency checks on frozen GZ594 fields.
const frozen={
  "fixedInput": {
    "year": "己亥",
    "day": "壬辰",
    "hourBranch": "午",
    "hourCode": {
      "label": "丙午",
      "nayin": "水"
    }
  },
  "rows": [
    {
      "J": 5,
      "label": "授时口径（邢氏）",
      "shift": 11,
      "fate": "寅",
      "star": "木星",
      "lessons": [
        "戌壬",
        "酉戌",
        "卯辰",
        "寅卯"
      ],
      "trans": [
        "戌",
        "酉",
        "申"
      ],
      "gods": [
        "白虎",
        "太常",
        "玄武"
      ],
      "className": "知一",
      "hourCode": {
        "label": "丙午",
        "nayin": "水"
      },
      "fateCode": {
        "label": "丙寅",
        "nayin": "火"
      }
    },
    {
      "J": 4,
      "label": "大统口径（邢氏转述）",
      "shift": 10,
      "fate": "丑",
      "star": "土星",
      "lessons": [
        "酉壬",
        "未酉",
        "寅辰",
        "子寅"
      ],
      "trans": [
        "寅",
        "子",
        "戌"
      ],
      "gods": [
        "六合",
        "青龙",
        "白虎"
      ],
      "className": "元首",
      "hourCode": {
        "label": "丙午",
        "nayin": "水"
      },
      "fateCode": {
        "label": "丁丑",
        "nayin": "水"
      }
    }
  ]
};
function run(frozen){
 const b="子丑寅卯辰巳午未申酉戌亥",s="甲乙丙丁戊己庚辛壬癸",m=(x,n=12)=>(x%n+n)%n;
 const h=b.indexOf(frozen.fixedInput.hourBranch),d=s.indexOf(frozen.fixedInput.day[0]);
 const rows=frozen.rows.map(r=>({...r,forward:b[m(3+r.J-h)],inverse:b[m(3+h-r.J)],fixedMonthProxy:b[m(3+5-h)],offset:r.shift,computedHour:s[m(2*d+h,10)]+b[h]}));
 const first=rows[0],second=rows[1];
 const sameMap=[{J:5,h:6,d},{J:6,h:7,d}].map(x=>({...x,offset:m(x.J-x.h),fate:b[m(3+x.J-x.h)],hour:s[m(2*x.d+x.h,10)]+b[x.h]}));
 const opposite=[{J:5,h:6,d},{J:5,h:6,d:m(d+1,10)}].map(x=>({...x,offset:m(x.J-x.h),fate:b[m(3+x.J-x.h)],hour:s[m(2*x.d+x.h,10)]+b[x.h]}));
 const checks={sameDayHour:rows.every(r=>r.computedHour===frozen.fixedInput.hourCode.label),forwardTwo:rows.every(r=>r.forward===r.fate),inverseFails:rows.every(r=>r.inverse!==r.fate),fixedProxyFailsSecond:second.fixedMonthProxy!==second.fate,distinctLesson: first.lessons.every((v,i)=>v!==second.lessons[i]),differentClass:first.className!==second.className,dayHourNotEnough: first.computedHour===second.computedHour&&first.fate!==second.fate,rotationNotEnough:sameMap[0].offset===sameMap[1].offset&&sameMap[0].hour!==sameMap[1].hour,dayIndependent:opposite[0].offset===opposite[1].offset&&opposite[0].hour!==opposite[1].hour};
 if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));return {scope:"Frozen GZ594 same historical working example, not independent new charts or actual birth; fixed month proxy synthetic; two collisions synthetic",rows,sameMap,opposite,checks};
}
console.log(JSON.stringify(run(frozen),null,2));
