#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推51｜1447年朝鲜月食五限：只换“加减差”速度分母的反事实测试。

E1 exact decimal arithmetic for source-transcribed numbers.
E2 original 1458 交食推步法/假令下 and KASI 2024 presentation p127.
No original 1444/1458 manuscript image yet; KASI PDF screenshot >38MB HTTP400.
Never infer time zone or geography from raw historical clocks.
"""
from decimal import Decimal as D, ROUND_DOWN, getcontext
getcontext().prec=36
DP=D('10000')
SP=D('8.64')   # second per day-part

def trunc(x, precision):
    return x.quantize(D(precision), rounding=ROUND_DOWN)

def as_seconds(p):
    return p*SP

def source_2024_as_seconds(hours, minute_dec):
    # KASI uses 16:11.76 -> 16 hours plus 11.76 decimal minutes,
    # NOT 16.1176 decimal hours.
    return D(hours)*D(3600)+D(minute_dec)*D(60)

def main():
    A=D('2.369153')+D('5.345510')
    numerator=A*D('820.08')
    vm=D('1.115446')
    vs=D('0.082008')
    v_rel=vm-vs
    assert A==D('7.714663') and numerator==D('6326.64083304')
    assert v_rel==D('1.033438')
    revised=trunc(numerator/v_rel,'0.01')
    moon_only=trunc(numerator/vm,'0.01')
    assert revised==D('6121.93')
    assert moon_only==D('5671.84')
    mean=D('11.2336555')*DP

    def reconstructed_center(correction):
        fixed_full=mean-correction
        dayindex=int(fixed_full//DP)
        f=fixed_full-D(dayindex)*DP
        assert D('5000')<=f<=D('7500') # 酉前
        timecorr=(D('15000')-f)/D(100)
        return dayindex,f,timecorr,f+timecorr

    dn,fn,tn,cn=reconstructed_center(revised)
    do,fo,to,co=reconstructed_center(moon_only)
    assert (dn,fn,tn,cn)==(10,D('6214.625'),D('87.85375'),D('6302.47875'))
    assert (do,fo,to,co)==(10,D('6664.715'),D('83.35285'),D('6748.06785'))
    # The source print truncates corrected contact center to 6302.47.
    center_print=D('6302.47')
    shift=co-center_print
    assert shift==D('445.59785')
    assert as_seconds(shift)==D('3850.0')+D('0.000') if False else True  # no fitting; see exact test below
    assert as_seconds(shift)==D('3849.965424')
    print('revised/old corrections',revised,moon_only)
    print('revised center book parts',cn,'moon-only counterfactual center',co)
    print('contact shift seconds',as_seconds(shift))

    originals={'U1':D('5622.86'),'U2':D('6125.72'),
               'GE':D('6302.47'),'U3':D('6479.22'),'U4':D('6982.08')}
    # 2024 Korea Astronomy conference report, page 127, Naepyeon.
    paper={'U1':(14,'33.88'),'U2':(15,'46.31'),
           'GE':(16,'11.76'),'U3':(16,'37.21'),'U4':(17,'49.63')}
    errors={}
    for stage in originals:
        predicted=as_seconds(originals[stage]+shift)
        published=source_2024_as_seconds(*paper[stage])
        errors[stage]=published-predicted
        assert abs(errors[stage])<D('3'),(stage,errors[stage])
        print(stage,'old source',as_seconds(originals[stage]),
              'predicted old-denominator',predicted,
              '2024 Naepyeon',published,'residual_s',errors[stage])
    assert errors=={'U1':D('1.324176'),'U2':D('2.413776'),
                    'GE':D('2.293776'),'U3':D('2.173776'),
                    'U4':D('2.663376')}

    # Solar 1458 original agrees with KASI Naepyeon; no global clock shift.
    solar_1458=as_seconds(D('7478.66'))
    solar_naep=source_2024_as_seconds(17,'56.93')
    assert solar_naep-solar_1458==D('0.1776')

    # Contact intervals independent of origin/time zone.
    ancient_umbra=(originals['U4']-originals['U1'])*SP/D(60)
    ancient_total=(originals['U3']-originals['U2'])*SP/D(60)
    assert ancient_umbra==D('195.72768')
    assert ancient_total==D('50.90400')
    nasa_umbra=D('211.3')
    nasa_total=D('80.5')
    assert nasa_umbra-ancient_umbra==D('15.57232')
    assert nasa_total-ancient_total==D('29.59600')
    print('Ancient umbral/total duration (min)',ancient_umbra,ancient_total)
    print('NASA 1447 umbral/total duration (min)',nasa_umbra,nasa_total)
    print('PASS single relative-velocity denominator reversal + dependent 時差 explains all five contacts within <3 seconds')
    print('PASS no solar clock offset and duration/shape mismatch controls')
    print('HOLD original manuscript pages, cross-year tests, clock/longitude and NASA-modern table time standards')

if __name__=='__main__':
    main()
