import random
import py_dss_interface
import pathlib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import os
import xlsxwriter

dss = py_dss_interface.DSS(r"D:\OpenDSS")
dss_file = r"D:\OpenDSS\IEEETestCases\DG_Protection\DG_Prot_Fdr_edited.dss"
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

dss.text("edit Transformer.Tg buses=(Bt Bg)")
dss.text(f"New Generator.PV1 phases=3 bus=Bg kva=2500 kw=2500 kV=.6 model=7 basefreq=60 PF=1 Vminpu=0.8333")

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

dss.text(f"monitor.A.action=take")
dss.text(f"monitor.B.action=take")
dss.text(f"monitor.D.action=take")
dss.text(f"monitor.F1.action=take")
dss.text(f"monitor.F2.action=take")
dss.text(f"monitor.LV.action=take")
dss.text(f"monitor.Bseq.action=take")
dss.text(f"monitor.LVseq.action=take")

dss.text(f"export monitors A")



dss.text("solve")

#apagar
# dss.text("Show Current Elem")
# dss.text("Show Power Elem")


pv_currents = 0
pv_currents_ang = 0
pv_currents = list()
pv_currents_ang = list()

source_currents = 0
source_currents_angles = 0
source_currents = list()
source_currents_angles = list()
dss.circuit.set_active_element("Vsource.SOURCE")
source_currents.append(dss.cktelement.currents_mag_ang[0:6:2])
source_currents_angles.append(dss.cktelement.currents_mag_ang[1:7:2])

print(f"Correntes SOURCE (A) {source_currents}")
print(f"Correntes SOURCE ANG (A)  {source_currents_angles}" )


dss.circuit.buses_vmag_pu
vmax = max(dss.circuit.buses_vmag_pu)
vmin = min(dss.circuit.buses_vmag_pu)
feederhead_kW = -1*dss.circuit.total_power[0]
feederhead_kvar = -1*dss.circuit.total_power[1]
dss.circuit.total_power

# print(f"feeder kvar {feederhead_kvar}")
print(f"total power {dss.circuit.total_power}")

# dss.text("Export monitors demand")
# dss.text("Plot monitor object= demand channels=(1 3 5 )")
# dss.text("Export monitors pv_voltage")
# dss.text("Plot monitor object= pv_voltage channels=(1 3 5 ) bases=[462.277 462.277 462.277]")
# dss.text("Plot monitor object= pv_voltage channels=(9 11 13 )")

# dss.text("set mode=snapshot controlmode=static maxiter=150 toler=0.001")
#
# dss.text("solve")




# dss.text("Set controlmode=time")

# dss.text("set mode=dynamic controlmode=time  stepsize=0.001667 number=9600")
dss.text("set mode=dynamic controlmode=time  stepsize=0.0001 number=9600")

# dss.text("set mode=dynamic controlmode=time time=(0,0) stepsize=0.001667 number=9600")

# dss.text("edit Relay.A enabled=yes debugtrace=yes")
dss.text("edit Recloser.B enabled=yes")
# dss.text("edit Relay.D enabled=yes debugtrace=yes")+
dss.text("edit Fuse.F1 enabled=yes")
dss.text("edit Fuse.F2 enabled=yes")
dss.text("edit Relay.LV enabled=yes debugtrace=yes")
# dss.text("new Fault.Flt bus1=Bt phases=3 r=0.0001 temporary=yes")
# dss.text(f" New Relay.R1 MonitoredObj=Line.L1 type=current Phasecurve=very_inv TDPhase=0.5  PhaseTrip=80 GroundTrip=20 TDGround=1 enabled=yes Delay=0.0 debugtrace=yes")
# dss.text("new Fault.Flt bus1=Bm.1 phases=1 r=0.0001 ontime=1 temporary=yes")

# apagar
# dss.text("new Fault.fault bus1=Bt phases=3 r=0.0001 temporary=yes")
# dss.text("solve")

#apagar
# dss.text("Show eventlog")
# dss.text("export monitors all")

dss.text("Show Current Elem")
dss.text("Show Power Elem")
dss.text("Show Voltage Elem")

# dss.text("open transformer.tg 2")
# dss.text("set number=5")

# dss.text("Plot profile phases=all")


# df = pd.DataFrame({'col':source_currents_A})
# # df = pd.DataFrame(source_currents_A, columns=['Corrente'])
#
# print(df)
# print(df.describe())
# df



# df.to_excel(r"C:\Users\Daniel\Documents\Mestrado\2024-2025\Simulações\Book3.xlsx", index=False)


