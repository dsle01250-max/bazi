import json, math
from fractions import Fraction as F
# Source 8.2/8.3 and Montelle appendix. All angles in arcseconds, all clock units in pala (1/3600 day).
def ang(s,d,m=0,v=0): return F((s*30+d)*3600+m*60+v)
def sec(m,s=0): return F(m*60+s)
def interp(x,a,b): return a+(b-a)*x
mean=(ang(1,29,8,10)+ang(0,25,37,32)+ang(11,27,51,39))%(360*3600)+10
meanmotion=sec(59,8)
clock=F(34*60+33)-F(8*60+2)+F(-42,60)
mean_birth=mean+meanmotion*clock/3600
M=ang(2,23,3,37); ap=ang(2,17,20); prec=ang(0,16,45,18)
# Freeze independent manuscript-derived 5/6 degree table, source rounding at displayed seconds.
anom=(M-ap)/3600
rough_eq=interp(anom-5,sec(11,37),sec(13,56))
rough_true=M-sec(13,18)
X=(M+prec)/3600; Y=(rough_true+prec)/3600
arg=2*(X-90)
sine=21+20*(arg-10)/10
# Unclear divisor of sine route, preserved separately. Simple literal rule 3/5 of min quadrant distance.
ob_simple=F(3,5)*(X-90)
ob_print=8
bh=-rough_eq/360 # 10 times degrees, expressed as arcsec
fold=180-Y
cara=-(58+47+19*(fold-60)/30)
three=ob_print+bh+cara
# Other route: direct rising-time table, fixed cumulative 776 and current sign 342 pala.
oblique=776+342*(Y-90)/30
uniform=10*X
combined=oblique-uniform
# Nonhistorical exact geometry contrast, latitude from source gnomon ratio, epsilon stipulated.
phi=math.atan(float(F(35,6)/12)); eps=math.radians(23.5)
def oa(lam,phi):
    l=math.radians(float(lam)); ra=math.degrees(math.atan2(math.cos(eps)*math.sin(l),math.cos(l)))%360
    dec=math.asin(math.sin(eps)*math.sin(l))
    return ra-math.degrees(math.asin(math.tan(phi)*math.tan(dec)))
geo=(oa(Y,phi)-float(X))*10; equator=(oa(Y,0)-float(X))*10
# Source reported corrections; compare sum and closure without using result to fit.
yearly=[9,-2,-115]; monthly=[25,-22,-63]
mo_mean=ang(3,22,11,26); mo_eq=sec(75,23); mo_triad=-78; mo_target=ang(3,22,48,32); mo_rate=sec(57,17)
mo_un=mo_mean-mo_eq; mo_corrected=mo_mean+mo_triad-mo_eq
# Two time routes: common base 3;24,51, fractional increments from printed values.
base=3*3600+24*60+51
A=base+(1*3600+58*60+58)
B=base+(1*3600+57*60+50)+78-10
A_exact=base+(mo_target-ang(3,20,54,57))/mo_rate*3600
B_exact=base+(mo_target-mo_un)/mo_rate*3600+78-10
# Native local partial table versus editor reconstructed table, not ancient original recovery.
# values below include third sexagesimal component as fraction of arcsecond.
reconstructed={5:sec(11,22)+F(26,60),6:sec(13,38)+F(28,60),34:sec(72,58)+F(52,60),35:sec(74,51)+F(31,60)}
def eq_modern_table(a):
    i=int(a); return interp(a-i,reconstructed[i],reconstructed[i+1])
month_arg=(mo_mean-ap)/3600
# Prescribed original apogee common. source printed anomaly should be 10;25,8,34 -> 34;51,26.
assert month_arg==F(34)+F(51,60)+F(26,3600)
assert mean==ang(2,22,37,31)
assert abs(mean_birth-M)<2
assert abs(rough_eq-sec(13,18))<1
assert meanmotion-sec(2,17)==sec(56,51)
assert abs(three-combined)<1
assert round(combined)==-113
assert sum(yearly)==-108
assert sum(monthly)==-60 and sum(monthly)!=mo_triad
assert mo_un==ang(3,20,56,3)
assert mo_corrected==ang(3,20,54,45)
assert mo_corrected-ang(3,20,54,57)==-12
assert A==B==5*3600+23*60+49
assert abs(A_exact-B_exact)<2
assert abs(geo-equator)>100
result={"birth":{"mean_at_ruler_arcsec":mean,"time_delta_pala":clock,"mean_recomputed_arcsec":mean_birth,"mean_residual_arcsec":mean_birth-M,"solar_equation_interp_arcsec":rough_eq,"sine_interpolated":sine,"simple_obliquity_literal_arcsec":ob_simple,"printed_obliquity_arcsec":ob_print,"eccentricity_arcsec":bh,"ascensional_arcsec":cara,"triad_component_sum_arcsec":three,"oblique_pala":oblique,"uniform_pala":uniform,"triad_direct_numeric_arcsec":combined,"exact_geometry_phi_deg":math.degrees(phi),"exact_geometry_eps_deg":23.5,"exact_geometry_pala":geo,"equator_pala":equator,"mean_motion_conversion_arcsec_per_pala":meanmotion/3600,"appendix_equation_arcsec":eq_modern_table(anom),"appendix_minus_source_arcsec":eq_modern_table(anom)-sec(13,18)},"annual":{"component_sum_arcsec":sum(yearly),"recorded_triad_arcsec":-108,"printed_corrected_mean_minus_true_arcsec":ang(2,23,2,55)-ang(2,22,48,38),"printed_equation_arcsec":sec(13,25)},"month":{"component_sum_arcsec":sum(monthly),"recorded_triad_arcsec":mo_triad,"raw_true_arcsec":mo_un,"corrected_true_arcsec":mo_corrected,"corrected_minus_second_reading_arcsec":mo_corrected-ang(3,20,54,57),"appendix_eq_arcsec":eq_modern_table(month_arg),"appendix_minus_source_arcsec":eq_modern_table(month_arg)-mo_eq,"printed_route_A_pala":A,"printed_route_B_pala":B,"exact_route_A_pala":A_exact,"exact_route_B_pala":B_exact,"exact_A_minus_B_seconds":(A_exact-B_exact)*24,"component_sum_change_clock_seconds_if_time_route":(sum(monthly)-mo_triad)*24},"assertions":15}
print(json.dumps(result,default=float,indent=2))
