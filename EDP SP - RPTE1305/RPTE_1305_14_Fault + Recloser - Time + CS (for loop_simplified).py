import random
import py_dss_interface
import pathlib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import os
import xlsxwriter
import ast


dss = py_dss_interface.DSS(r"D:\OpenDSS")
dss_file = r"C:\Users\Daniel\Masters\venv\BDGD3\bdgd2opendss-master\dss_models_output\RPTE1305\Master__202212391_RPTE1305_--MBS-1P----.dss"
dss.text(f"compile [{dss_file}]")

TCC_curve = r"D:\OpenDSS\IEEETestCases\34Bus\TCC_Curve.dss"


# variables
circuit_pu = 1.045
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

random.seed(location)

mv_buses = list()
buses_no3ph = list()
buses_3ph = list()
bus_voltage_dict = dict()

current_element = 0
current_element = list()
power_element = 0
power_element = list()
voltage_element = 0
voltage_element = list()
k=0

dss.text("set maxcontroliter=1000")
dss.text("set mode=daily")
dss.text("set number=1")
dss.text("set stepsize=0.01s")
dss.text("set hour=13")


# create PV System

# inputs
curve_x = "[0 25 75 100]"
curve_y = "[1.2 1.0 0.8 0.6]"

curve_x_eff = "[.1 .2 .4 1.0]"
curve_y_eff = "[.86 .9 .93 .97]"
curve_sun = "[0 0 0 0 0 0 .1 .2 .3 .5 .8 .9 1.0 1.0 .99 .9 .7 .4 .1 0 0 0 0 0 ]"
curve_temp = "[25 25 25 25 25 25 25 25 35 40 45 50 60 60 55 40 35 30 25 25 25 25 25 25]"
pot_trafo_pv = 1000 #kVA
irrad = .98
pvsystem_power = 1000 # system power (kW)
T_base = 25 #°C
cut_in = 0.1 #%
cut_out = 0.1 #%
#
dss.text("ClearBusMarkers")

pv_bus = 'MT410622414270928PI08'
fault_bus = 822
pot_trafo_pv = 2500 #kVA\


dss.text(f"New Generator.PV1 phases=3 bus=trafo_pv kva={pot_trafo_pv} kw={pot_trafo_pv} kV=.8 model=1 basefreq=60 PF=1 Vminpu=0.888")
dss.text(f"New Transformer.pv_up phases=3 Windings=3 xhl=4.08")
dss.text(f"~ wdg=1 bus=trafo_pv  conn=wye kV=.8  kva={pot_trafo_pv}   %r=0.95")
dss.text(f"~ wdg=2 bus={pv_bus}  conn=wye kv=13.8  kva={pot_trafo_pv}    %r=0.95")

dss.text(f"New Transformer.cs_up phases=3 Windings=3 xhl=4.08")
dss.text(f"~ wdg=1 bus=trafo_cs  conn=wye kV=.8  kva={pot_trafo_pv}   %r=0.95")
dss.text(f"~ wdg=2 bus={pv_bus}  conn=wye kv=13.8  kva={pot_trafo_pv}    %r=0.95")

#EDIT IT - BELOW
# dss.text("New monitor.current_PV element=Transformer.pv_up terminal=1 mode=0 ppolar=no")

C_array_VI="[ 1.1 1.3 1.5 2 3 4 5 6 7 8 9 10 20 50 100]"
T_array_VI="[ 93.872 28.9113 16.179 7.0277 2.9423 1.7983 1.3081 1.0513 0.8995 0.8023 0.7361 0.6891 0.5401 0.4988 0.493]"

C_array_EI = "[ 1.1 1.3 1.5 2 3 4 5 6 7 8 9 10 20 50 100]"
T_array_EI = "[ 134.407 40.9913 22.6817 9.5217 3.6467 2.0017 1.2967 0.9274 0.7092 0.5693 0.4742 0.4065 0.1924 0.133 0.1245]"


C_array_10K = "[22.749 22.2946 22.2880 22.3897 23.74333 25.32012 28.2347 34 44 59 86 133 206 310 436 585 777 1094 1570 3208]"
T_array_10K = "[300 205 88 38 17 9.16834875 5.36 2.92 1.57 0.8081075 0.374234 0.16753075 0.077263  0.0400 0.026623 0.02013675 0.017236125 0.015416625 0.014276375 0.0136305]"

C_array_15K = "[36.319 36.7864 37.733 39.388 42.161 46 51.285 59 71 86 127 194 282 417 631 878 1154 1592 2329 4094]"
T_array_15K = "[283 160 28.5 24 11.94 6.73 3.972 2.5 1.53 1 0.468 0.1948 0.0984 0.0537 0.03 0.022 0.0182 0.016 0.0146 0.0138]"

C_array_25K = "[ 57.264 57.8287 58.718 60.4 63.93 68.96 76 89 104 128 178 249 362 555 770 1031 1361 1807 2467 3536 5616]"
T_array_25K = "[ 281 172 76 34 15.3 8.4 5.09 3.06 1.941 1.204 0.5978 0.304 0.153 0.073 0.044 0.031 0.023 0.019 0.01642 0.01482 0.013877625]"


dss.text(f" New TCC_Curve.very_inv npts=15 C_array={C_array_VI} T_array={T_array_VI}")
dss.text(f" New TCC_Curve.ext_inv npts=15 C_array={C_array_EI} T_array={T_array_EI}")
dss.text(f" New TCC_Curve.10K npts=20 C_array={C_array_10K} T_array={T_array_10K}")
dss.text(f" New TCC_Curve.15K npts=20 C_array={C_array_15K} T_array={T_array_15K}")
dss.text(f" New TCC_Curve.25K npts=21 C_array={C_array_25K} T_array={T_array_25K}")


# #  FuseCurve=Klink RatedCurrent=65
# dss.text(f" New Relay.R1 MonitoredObj=Line.L1 MonitoredTerm=1 type=current Phasecurve=very_inv TDPhase=0.5  PhaseTrip=80 GroundTrip=20 TDGround=1 enabled=yes Delay=0.0 debugtrace=yes")
# dss.text(f" New Relay.R2_fast MonitoredObj=Line.L14a MonitoredTerm=1 type=current Phasecurve=ext_inv TDPhase=0.01  PhaseTrip=50 GroundTrip=15 TDGround=0.25  enabled=no Delay=0.0 debugtrace=yes")
# dss.text(f" New Relay.R2_delayed MonitoredObj=Line.L14a MonitoredTerm=1 type=current Phasecurve=very_inv TDPhase=0.6  PhaseTrip=50 GroundTrip=15 TDGround=0.90 enabled=yes Delay=0.0 debugtrace=yes")
#
# dss.text(f" New Relay.fuse_10K_F1 MonitoredObj=Line.L4A MonitoredTerm=1 type=current Phasecurve=10K TDPhase=1  PhaseTrip=1 GroundTrip=10 TDGround=1 enabled=yes Delay=0.0 debugtrace=yes")
# dss.text(f" New Relay.fuse_15K_F2 MonitoredObj=Line.L8 MonitoredTerm=1 type=current Phasecurve=15K TDPhase=1  PhaseTrip=1 GroundTrip=15 TDGround=1 enabled=yes Delay=0.0 debugtrace=yes")
# dss.text(f" New Relay.fuse_10K_F3 MonitoredObj=Line.L10a MonitoredTerm=1 type=current Phasecurve=10K TDPhase=1  PhaseTrip=1 GroundTrip=10 TDGround=1 enabled=yes Delay=0.0 debugtrace=yes")
# dss.text(f" New Relay.fuse_10K_F4 MonitoredObj=Line.L12A MonitoredTerm=1 type=current Phasecurve=10K TDPhase=1  PhaseTrip=1 GroundTrip=10 TDGround=1 enabled=yes Delay=0.0 debugtrace=yes")
# dss.text(f" New Relay.fuse_15K_F5 MonitoredObj=Line.L26A MonitoredTerm=1 type=current Phasecurve=15K TDPhase=1  PhaseTrip=1 GroundTrip=15 TDGround=1 enabled=yes Delay=0.0 debugtrace=yes")
# dss.text(f" New Relay.fuse_15K_F7 MonitoredObj=Line.L28A MonitoredTerm=1 type=current Phasecurve=15K TDPhase=1  PhaseTrip=1 GroundTrip=15 TDGround=1 enabled=yes Delay=0.0 debugtrace=yes")
# dss.text(f" New Relay.fuse_25K_F8 MonitoredObj=Line.L18 MonitoredTerm=1 type=current Phasecurve=25K TDPhase=1  PhaseTrip=1 GroundTrip=25 TDGround=1 enabled=yes Delay=0.0 debugtrace=yes")
# dss.text(f" New Relay.fuse_10K_F9 MonitoredObj=Capacitor.C844 MonitoredTerm=1 type=current Phasecurve=10K TDPhase=1  PhaseTrip=1 GroundTrip=10 TDGround=1 enabled=yes Delay=0.0 debugtrace=yes")
# dss.text(f" New Relay.fuse_10K_F10 MonitoredObj=Capacitor.C848 MonitoredTerm=1 type=current Phasecurve=10K TDPhase=1  PhaseTrip=1 GroundTrip=10 TDGround=1 enabled=yes Delay=0.0 debugtrace=yes")
# dss.text(f" New Relay.fuse_15K_F11 MonitoredObj=Line.L20 MonitoredTerm=1 type=current Phasecurve=15K TDPhase=1  PhaseTrip=1 GroundTrip=15 TDGround=1 enabled=yes Delay=0.0 debugtrace=yes")

# dss.text(f"New monitor.current_R1 element=Line.L14a terminal=1 mode=0 ppolar=no")
# dss.text(f"New monitor.current_R2_fast element=Line.L14a terminal=1 mode=0 ppolar=no")

dss.solution.dbl_hour = 13

dss.text("solve")
# dss.text("Show Voltage Elem")
# dss.text("Show Power Elem")


current_element = 0
current_element = list()
current_element_angle = 0
current_element_angle = list()
power_element = 0
power_element = list()

k=0
o=0

pv_bus = 'MT4213466344035451PT05'
# fault_bus = 822
pot_trafo_pv = 3000 #kVA\
f=1
r=0.001
bus_falta = 'MT426366444313429PT05'

# bus_list = ["Vsource.SOURCE", "Transformer.pv_up", "Generator.PV1","MT4232102344135207PT05","Line.SBT_307630624_F","Line.SBT_31931770_B"]
bus_list = ["Vsource.SOURCE", "MT4232102344135207PT05","Line.SBT_307630624_F","Line.SBT_31931770_B"]

GD_list = ["Transformer.pv_up","Transformer.cs_up"]
# GD_list = ["Transformer.pv_up"]
# bus_GD_list = ['MT4213466344035451PT05','MT4195528543907766PT05','MT4228463144117612PT05','MT4228463144117612PT05','MT424736164429225PT05','MT4249066844340256PT05','MT426366444313429PT05','MT4259433844288394PT05','MT4255007244185133PT05','MT4249198944104542PT05']
bus_GD_list = ['MT4213466344035451PT05']

# pot_trafos = [ 000.1, 500, 1000, 1500, 2000, 2500, 3000]
pot_trafos = [500]

dss.solution.dbl_hour = 13

current_IC = 0
source_currents = 0
source_currents = list()


source_currents_angle = 0
source_currents_angle = list()
source_currents_angle = 0
source_currents_angle = list()

dss.circuit.set_active_element("Transformer.pv_up")
source_currents.append(dss.cktelement.currents_mag_ang[0:6:2])
source_currents_angle.append(dss.cktelement.currents_mag_ang[1])
dss.text(f"New ISource.IPV phases=3 Bus1=trafo_cs, amps ={current_IC}")
dss.text(f"new Fault.curto bus1={bus_falta} phases={f} r={r} temporary=no enabled=yes")
dss.circuit.set_active_element("Fault.curto")
print(dss.cktelement.currents_mag_ang[0:6:2])


for i in bus_GD_list:
    pv_bus = i
    print(pv_bus)
    dss.circuit.set_active_element('Transformer.pv_up')
    dss.text(f"Edit Transformer.pv_up wdg=2 bus={pv_bus}  conn=wye kv=24.9  kva=5000   %r=0.95")
    dss.circuit.set_active_element('Transformer.cs_up')
    dss.text(f"Edit Transformer.cs_up wdg=2 bus={pv_bus}  conn=wye kv=24.9  kva=5000   %r=0.95")

    for n in pot_trafos:
        pot_trafo_pv = n
        print(pot_trafo_pv)
        dss.circuit.set_active_element('Generator.PV1')
        dss.text(f"Edit Generator.PV1 kva={pot_trafo_pv} kw={pot_trafo_pv} enabled=yes")
        dss.text("set mode=daily")
        dss.text("set number=1")
        # dss.text("set stepsize=0.01s")
        dss.text("set hour=13")
        dss.solution.dbl_hour = 13
        dss.circuit.set_active_element('Fault.curto')
        dss.text(f"edit Fault.curto enabled=no")
        dss.text("solve")
        stage = 'no fault'

        for k in bus_list:
            # power_element.append(pv_bus)
            # power_element.append(pot_trafo_pv)
            dss.circuit.set_active_element(k)
            current_element.append(pv_bus)
            current_element.append(pot_trafo_pv)
            current_element.append(stage)
            current_element.append(dss.cktelement.name)
            current_element.append(dss.cktelement.currents_mag_ang[0:6:2])
        print(f"current buses pre fault {current_element}")

        for o in GD_list:
            dss.circuit.set_active_element(o)
            current_element.append(pv_bus)
            current_element.append(pot_trafo_pv)
            current_element.append(stage)
            current_element.append(dss.cktelement.name)
            current_element.append(dss.cktelement.currents_mag_ang[8:14:2])
        print(f"current GD pre fault {current_element}")

        dss.text("Set controlmode=time")
        dss.text("Set stepsize=0.001s")

        current_IC = pot_trafo_pv / 1.73 / 3 * 3.682 * 1.5

        source_currents = 0
        source_currents = list()
        source_currents_angle = 0
        source_currents_angle = list()
        dss.circuit.set_active_element("Transformer.pv_up")
        source_currents.append(dss.cktelement.currents_mag_ang[0:6:2])
        source_currents_angle.append(dss.cktelement.currents_mag_ang[1])
        dss.circuit.set_active_element('Generator.PV1')
        dss.text("edit Generator.PV1 enabled=no")
        dss.circuit.set_active_element('ISource.IPV')
        dss.text(f"edit ISource.IPV phases=3 Bus1 = trafo_cs, amps ={current_IC}, ang={source_currents_angle} enabled=yes")
        print("corrente fonte corrente")
        print(dss.cktelement.currents_mag_ang[0:6:2])

        dss.circuit.set_active_element('Fault.curto')
        dss.text(f"edit Fault.curto enabled=yes")
        print("corrente falta")
        print(dss.cktelement.currents_mag_ang[0:6:2])
        # source_currents_angle.append(dss.cktelement.currents_mag_ang[1])
        # dss.text("edit Fault.curto enabled=no")
        dss.text("set number=10")
        dss.text("solve")
        stage = 'fault'

        for p in bus_list:
            dss.circuit.set_active_element(p)
            current_element.append(pv_bus)
            current_element.append(pot_trafo_pv)
            current_element.append(stage)
            current_element.append(dss.cktelement.name)
            current_element.append(dss.cktelement.currents_mag_ang[0:6:2])
        print(f"current buses pos fault {current_element}")

        for q in GD_list:
            dss.circuit.set_active_element(q)
            current_element.append(pv_bus)
            current_element.append(pot_trafo_pv)
            current_element.append(stage)
            current_element.append(dss.cktelement.name)
            current_element.append(dss.cktelement.currents_mag_ang[8:14:2])
        print(f"current GD post fault {current_element}")

        dss.circuit.set_active_element('Fault.curto')
        dss.text("edit Fault.curto enabled=no")
        dss.circuit.set_active_element('ISource.IPV')
        dss.text("edit ISource.IPV enabled=no")
        dss.circuit.set_active_element('Generator.PV1')
        dss.text("edit Generator.PV1 enabled=yes")

from datetime import datetime
now = datetime.now()
time = now.strftime('%d_%m_%y_%H_%M')

df = pd.DataFrame({'Current':current_element})

records_current = [
    current_element[i:i+5]
    for i in range(0, len(current_element), 5)
]

df_current = pd.DataFrame(records_current, columns=['pv_bus', 'pot_trafo_pv', 'stage', 'element', 'current_values'])

df_current[['Current A', 'Current B', 'Current C']] = pd.DataFrame(
    df_current['current_values'].tolist(), index=df_current.index
)
df_current = df_current.drop(columns=['current_values'])
df_current[['Current A', 'Current B', 'Current C']] = df_current[['Current A', 'Current B', 'Current C']].round(4)
df_current['Max Current'] = df_current[['Current A', 'Current B', 'Current C']].max(axis=1)
df_current['Max Current'] = df_current['Max Current'].round(4)

# Export to Excel'


df_current.to_excel(
    fr"C:\Users\Daniel\Documents\Mestrado\2024-2025\Simulações\RPTE\RTPE_14_Fault_{bus_falta}_{time}.xlsx",
    index=False
)

