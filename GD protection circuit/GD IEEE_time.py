import random
import py_dss_interface
import pathlib
import matplotlib.pyplot as plt
import numpy as np


dss = py_dss_interface.DSS(r"D:\OpenDSS")
dss_file = r"D:\OpenDSS\IEEETestCases\DG_Protection\DG_Prot_Fdr_rev_12_10_24.dss"
# dss_file = r"D:\OpenDSS\IEEETestCases\34Bus\ieee34Mod2.dss"
dss.text(f"compile [{dss_file}]")

circuit_pu = 1.0475
load_mult = 0.2
percent = 0.2
p_step = 1
kva_to_kw = 1
location = 114
pf = 1
v_limit = 1.05
i=0
j=0
k=0
buses = dss.circuit.buses_names

random.seed(location)

mv_buses = list()
buses_no3ph = list()
buses_3ph = list()
bus_voltage_dict = dict()

curve_x = "[0 25 75 100]"
curve_y = "[1.2 1.0 0.8 0.6]"

curve_x_eff = "[.1 .2 .4 1.0]"
curve_y_eff = "[.86 .9 .93 .97]"
curve_sun = "[0 0 0 0 0 0 .1 .2 .3 .5 .8 .9 1.0 1.0 .99 .9 .7 .4 .1 0 0 0 0 0 ]"
curve_temp = "[25 25 25 25 25 25 25 25 35 40 45 50 60 60 55 40 35 30 25 25 25 25 25 25]"
pot_trafo_pv = 1700 #kVA
irrad = .98
pvsystem_power = 1600 # system power (kW)
T_base = 25 #°C
cut_in = 0.1 #%
cut_out = 0.1 #%

dss.text("set mode=daily")
dss.text("set number=1")
dss.text("set stepsize=0.1s")
dss.text("set hour=13")

pot_trafo_pv = 0.001
r=0.0001
f=1
bus_GD='B1'
bus_falta = 'lat2'

# corr_falta=29.0168667*15.58
# corr_falta=45.4311*15.58
# corr_falta=86.1705*15.58
# corr_falta=114.4*15.58
corr_falta=142.4756667*15.58

dss.text(f"New Generator.PV1 phases=3 bus=Bg kva={pot_trafo_pv} kw={pot_trafo_pv} kV=.8 model=7 basefreq=60 PF=1 Vminpu=0.76923")

dss.text(f"New Load.Load_Bp Bus1=Bp Phases=3 Conn=Wye Model=1 kV=12.47 kW=500 kVAR=200")
dss.text(f"New Load.Load_B1 Bus1=B1 Phases=3 Conn=Wye Model=1 kV=12.47 kW=500 kVAR=200")
dss.text(f"New Load.Load_B2 Bus1=B2 Phases=3 Conn=Wye Model=1 kV=12.47 kW=500 kVAR=200")

# dss.text(f"new Transformer.Tg phases=3 Windings=3 xhl=5")
# dss.text(f"~ wdg=1 bus=Bg  conn=wye kV=.6 kva=1700   %r=0.95")
# dss.text(f"~ wdg=2 bus=Bt  conn=wye kv=12.47  kva=1700    %r=0.95")


# pv_activation = "yes"
# dss.text(f"PVSystem.PV.enabled={pv_activation}")
#
# dss.text(f"New monitor.PV_power element=Transformer.Tg terminal=1 mode=1 ppolar=no")
# dss.text(f"New monitor.PV_variables element=PVSystem.PV terminal=1 mode=3 ppolar=no")
# dss.text(f"New monitor.PV_voltage element=PVSystem.PV terminal=1 mode=0")


dss.text(f"new monitor.A element=Line.L1 Terminal=1 residual=yes Mode=32")
dss.text(f"new monitor.B element=Line.L4 Terminal=1 residual=yes Mode=32")
dss.text(f"new monitor.D element=Line.L5 Terminal=1 residual=yes Mode=32")
dss.text(f"new monitor.F1 element=Line.La Terminal=1 Mode=32")
dss.text(f"new monitor.F2 element=Line.Lb Terminal=1 Mode=32")
dss.text(f"new monitor.LV element=Transformer.Tg Terminal=2 residual=yes Mode=32")
dss.text(f"new monitor.Bseq element=Line.L4 Terminal=1 Mode=48")
dss.text(f"new monitor.LVseq element=Transformer.Tg Terminal=2 Mode=48")

dss.text("solve")

# dss.text("Show Current Elem")
# dss.text("Show Power Elem")

# dss.text("Export monitors demand")
# dss.text("Plot monitor object= demand channels=(1 3 5 )")
# dss.text("Export monitors pv_voltage")
# dss.text("Plot monitor object= pv_voltage channels=(1 3 5 ) bases=[462.277 462.277 462.277]")
# dss.text("Plot monitor object= pv_voltage channels=(9 11 13 )")

# dss.text("set mode=snapshot controlmode=static maxiter=150 toler=0.001")
#
# dss.text("solve")

dss.text("edit Recloser.A enabled=yes ")
dss.text("edit Recloser.B enabled=yes")
dss.text("edit Recloser.D enabled=yes ")
dss.text("edit Fuse.F1 enabled=yes")
dss.text("edit Fuse.F2 enabled=yes")
dss.text("edit Relay.LV enabled=no debugtrace=yes")

dss.text("edit Recloser.A enabled=no ")
dss.text("edit Recloser.B enabled=no")
dss.text("edit Recloser.D enabled=no ")
# dss.text("edit Fuse.F1 enabled=no")
# dss.text("edit Fuse.F2 enabled=no")
# dss.text("edit Relay.LV enabled=no debugtrace=no")

# dss.text("Set controlmode=time")
# dss.text("set mode=dynamic controlmode=time  stepsize=0.001667 number=9600")

# modo oficial
dss.text("set mode=dynamic controlmode=time  stepsize=0.0001 number=99600")

# testar com time mode depois
# dss.text("Set controlmode=time")

# dss.text("set mode=dynamic controlmode=time time=(0,0) stepsize=0.001667 number=9600")


# dss.text("new Fault.Flt bus1=Bt phases=3 r=0.0001 temporary=yes")
# dss.text(f" New Relay.R1 MonitoredObj=Line.L1 type=current Phasecurve=very_inv TDPhase=0.5  PhaseTrip=80 GroundTrip=20 TDGround=1 enabled=yes Delay=0.0 debugtrace=yes")
# dss.text("new Fault.Flt bus1=Bm.1 phases=1 r=0.0001 ontime=1 temporary=yes")

current_IC = pot_trafo_pv/1.73/0.8/7.3/1.5

dss.text("edit Generator.PV1 enabled=no")


# dss.text(f"New ISource.IPV phases=3 Bus1 = trafo_cs, amps = 837")
# dss.text(f"New GeneratorIPV. phases=3 bus=trafo_pv kva={pot_trafo_pv} kw={pot_trafo_pv} kV=.8 model=7 basefreq=60 PF=1 Vminpu=0.8333")






dss.text(f"New ISource.IPV phases=3 Bus1={bus_GD}, amps = {current_IC}")
print(f"Current Source current (A)\n {current_IC}")

dss.text(f"new Fault.fault bus1={bus_falta} phases={f} r={r} temporary=yes")

# dss.text("open transformer.tg 2")
# dss.text("set number=5")
# dss.text("Visualize Currents Fault.fault")
dss.text("solve")

dss.text("Show eventlog")

# dss.text("export fault current")

dss.circuit.set_active_element('Fault.fault')
print(dss.cktelement.currents_mag_ang[0:6:2])

# dss.text("new Fault.fault bus1=B2 phases=3 r=0.001 temporary=yes")
#
# # dss.text("open transformer.tg 2")
# # dss.text("set number=5")
# # dss.text("Visualize Currents Fault.fault")
# dss.text("solve")
# dss.circuit.set_active_element('Fault.fault')
# print(dss.cktelement.currents_mag_ang[0:6:2])

# dss.text("export monitors all")
# dss.text("Show Power Elem")
# dss.text("Show Current Elem")
# dss.text("Show Voltage Elem")


# # dss.text("Visualize Currents Fault.fault")
# dss.text(f"new Fault.fault bus1=B2 phases={f} r={r} temporary=yes")
# dss.text("solve")
# dss.circuit.set_active_element('Fault.fault')
# # print('B2')
# print(dss.cktelement.currents_mag_ang[0:6:2])
#
# dss.text(f"new Fault.fault bus1=Bt phases={f} r={r} temporary=yes")
# dss.text("solve")
# dss.circuit.set_active_element('Fault.fault')
# # print('Bt')
# print(dss.cktelement.currents_mag_ang[0:6:2])
#
# dss.text(f"new Fault.fault bus1=Bp phases={f} r={r} temporary=yes")
# dss.text("solve")
# dss.circuit.set_active_element('Fault.fault')
# # print('Bp')
# print(dss.cktelement.currents_mag_ang[0:6:2])
#
# dss.text(f"new Fault.fault bus1=lat1 phases={f} r={r} temporary=yes")
# dss.text("solve")
# dss.circuit.set_active_element('Fault.fault')
# # print('lat1')
# print(dss.cktelement.currents_mag_ang[0:6:2])
#
# dss.text(f"new Fault.fault bus1=lat2 phases={f} r={r} temporary=yes")
# dss.text("solve")
# dss.circuit.set_active_element('Fault.fault')
# # print('lat2')
# print(dss.cktelement.currents_mag_ang[0:6:2])


# # dss.text("Visualize Currents Fault.fault")
# dss.text(f"new Fault.fault bus1=B2 phases={f} r={r} temporary=yes")
# dss.text("solve")
dss.circuit.set_active_element('Line.L4')
print('L4')
print(dss.cktelement.currents_mag_ang[0:6:2])

dss.circuit.set_active_element('Line.L1')
print('L1')
print(dss.cktelement.currents_mag_ang[0:6:2])

pot_trafos = [ 0.001, 500, 1000, 1500, 2000, 2500, 3000]
print('\n\n\n')

#
# for n in pot_trafos:
#     pot_trafo_pv = n
#     print(pot_trafo_pv)
#     current_IC = pot_trafo_pv / 1.73 / 0.8 / 7.3 / 1.5
#     dss.circuit.set_active_element('ISource.IPV')
#     # dss.text(f"New ISource.IPV phases=3 Bus1=Bp, amps = {current_IC}")
#     dss.text(f"Edit ISource.IPV amps={current_IC}")
#     print(current_IC)
#     dss.text("solve")
#     dss.circuit.set_active_element('Fault.fault')
#     print(dss.cktelement.currents_mag_ang[0:6:2])
#     dss.circuit.set_active_element('Line.L5')
#     # print('L4')
#     print(dss.cktelement.currents_mag_ang[0:6:2])
#     dss.circuit.set_active_element('Line.L1')
#     # print('L1')
#     print(dss.cktelement.currents_mag_ang[0:6:2])
#     dss.circuit.set_active_element('Line.Lb')
#     # print('Lb')
#     print(dss.cktelement.currents_mag_ang[0:6:2])