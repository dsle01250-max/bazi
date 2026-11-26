import swisseph as s
names="角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸"
for y in [1683,1684]:
    lo=s.julday(y,12,19); hi=s.julday(y,12,24)
    def fun(t):return (s.calc_ut(t,s.SUN,s.FLG_MOSEPH)[0][0]-270+180)%360-180
    for i in range(60):
        m=(lo+hi)/2
        if fun(m)<0:lo=m
        else:hi=m
    t=(lo+hi)/2
    J=int(t+0.5+8/24)
    print(y,s.revjul(t),J,(J+49)%60,names[(J+11)%28],(J-251)%420,names[(12*J+22)%28],names[(12*J+22+12*((J-251)%420//60))%28])
