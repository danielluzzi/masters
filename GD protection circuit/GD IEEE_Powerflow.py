import random
import py_dss_interface
import pathlib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import os
import xlsxwriter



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

pot_trafo_pv = 3000

dss.text(f"New Generator.PV1 phases=3 bus=Bg kva={pot_trafo_pv} kw={pot_trafo_pv} kV=.8 model=7 basefreq=60 PF=1 Vminpu=0.6667")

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


# dss.text(f"new monitor.A element=Line.L1 Terminal=1 residual=yes Mode=32")
# dss.text(f"new monitor.B element=Line.L4 Terminal=1 residual=yes Mode=32")
# dss.text(f"new monitor.D element=Line.L5 Terminal=1 residual=yes Mode=32")
# dss.text(f"new monitor.F1 element=Line.La Terminal=1 Mode=32")
# dss.text(f"new monitor.F2 element=Line.Lb Terminal=1 Mode=32")
# dss.text(f"new monitor.LV element=Transformer.Tg Terminal=2 residual=yes Mode=32")
# dss.text(f"new monitor.Bseq element=Line.L4 Terminal=1 Mode=48")
# dss.text(f"new monitor.LVseq element=Transformer.Tg Terminal=2 Mode=48")
#
# dss.text(f"monitor.A.action=take")
# dss.text(f"monitor.B.action=take")
# dss.text(f"monitor.D.action=take")
# dss.text(f"monitor.F1.action=take")
# dss.text(f"monitor.F2.action=take")
# dss.text(f"monitor.LV.action=take")
# dss.text(f"monitor.Bseq.action=take")
# dss.text(f"monitor.LVseq.action=take")
#
# dss.text(f"export monitors A")
# dss.text(f"plot monitor object=A channels=(1 3 5)")
#
# dss.text(f"export monitors B")
# dss.text(f"export monitors C")
# dss.text(f"export monitors D")
# dss.text(f"export monitors A")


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


dss.text("edit Recloser.A enabled=no")
dss.text("edit Recloser.B enabled=no")
dss.text("edit Recloser.D enabled=no")
dss.text("edit Fuse.F1 enabled=no")
dss.text("edit Fuse.F2 enabled=no")
dss.text("edit Relay.LV enabled=no")

# dss.text("Set controlmode=time")



# não utilizado
# dss.text("new Fault.Flt bus1=Bt phases=3 r=0.0001 temporary=yes")
# dss.text("new Fault.Flt bus1=Bm.1 phases=1 r=0.0001 ontime=1 temporary=yes")


# dss.text("set mode=dynamic controlmode=time time=(0,0) stepsize=0.001667 number=9600")
# dss.text("new Fault.fault bus1=Bm.1 phases=3 r=0.0001 temporary=yes")

# dss.text("open transformer.tg 2")
# dss.text("set number=5")

# dss.text("solve")

# dss.text("Show eventlog")

# dss.text("Show Current Elem")
# dss.text("Show Power Elem")
dss.text("Show Voltage Elem")


current_element = 0
current_element = list()
power_element = 0
power_element = list()
voltage_element = 0
voltage_element = list()
voltage_list = 0
voltage_list = list()
j=0

bus_list = ["Vsource.SOURCE", "Transformer.TG", "Generator.PV1","Line.L1","Line.L2","Line.L3", "Line.L4", "Line.L5"]
# GD_list = ["Transformer.pv_up","Transformer.cs_up"]
# voltage_list = ['bx', 'b0', 'b1', 'bm', 'b2', 'bt', 'bp', 'lat1', 'lat2', 'bg']
voltage_list = ["bx", "b0", "b1", "bm", "b2", "bt", "bp", "lat1", "lat2", "bg"]

pv_bus = 'bg'
# fault_bus = 824

# pot_trafos = [ 000.1, 500, 1000, 1500, 2000, 2500, 3000]
# # pot_trafos = [ 000.1,  2500, 3000,  5000]
#
#
# for n in pot_trafos:
#     pot_trafo_pv = n
#     print(pot_trafo_pv)
#     dss.circuit.set_active_element('Generator.PV1')
#     dss.text(f"Edit Generator.PV1 kva={pot_trafo_pv} kw={pot_trafo_pv}")
#     dss.text("solve")
#     dss.text("Show Voltage Elem")
#     # dss.text("Show Power Elem")
#     print(dss.circuit.buses_names)
#     print(dss.circuit.buses_vmag_pu)
#
#     for k in bus_list:
#         dss.circuit.set_active_element(k)
#         current_element.append(dss.cktelement.name)
#         current_element.append(dss.cktelement.currents_mag_ang[0:6:2])
#     print(f"current buses {current_element}")
#
#     for k in bus_list:
#         dss.circuit.set_active_element(k)
#         power_element.append(dss.cktelement.name)
#         power_element.append(dss.cktelement.powers[0:6:2])
#     print(f"power buses {power_element}")
#
    # não fuincionou
    #  for j in voltage_list:
    #     dss.circuit.set_active_bus(j)
    #     voltage_element.append(dss.bus.vmag_angle_pu[0])
    # print(f"vmag_angle_pu {voltage_element}")
    # print(dss.bus.vmag_angle_pu)



df3=pd.DataFrame(voltage_list)
df4=pd.DataFrame(voltage_element)
df5=pd.concat([df3,df4])


dss.circuit.buses_vmag_pu
vmax = max(dss.circuit.buses_vmag_pu)
vmin = min(dss.circuit.buses_vmag_pu)
feederhead_kW = -1*dss.circuit.total_power[0]
feederhead_kvar = -1*dss.circuit.total_power[1]
print(dss.circuit.total_power)

df = pd.DataFrame({'Current':current_element})
df1 = pd.DataFrame({'Power':power_element})


df2 = pd.concat([df, df1])
df6 = pd.concat([df2, df5])

# df6.to_excel(fr"C:\Users\Daniel\Documents\Mestrado\2024-2025\Simulações\NO_FAULT_GD_Protect_in_{pv_bus}_pot_{pot_trafo_pv}.xlsx", index=False)

