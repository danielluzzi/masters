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
# Line.SMT_271769979_B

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

# pv_bus = 'MT4232102344135207PT05'
fault_bus = 'MT4263000444309786PT05'
pot_trafo_pv = 0.001 #kVA\
# MT4232102344135207PT05
# MT41956565439235207PT05
#
# dss.text(f"New Generator.PV1 phases=3 bus=trafo_pv kva={pot_trafo_pv} kw={pot_trafo_pv} kV=.8 model=1 basefreq=60 PF=1 Vminpu=0.888")
# dss.text(f"New Transformer.pv_up phases=3 Windings=3 xhl=4.08")
# dss.text(f"~ wdg=1 bus=trafo_pv  conn=wye kV=.8  kva={pot_trafo_pv}   %r=0.95")
# dss.text(f"~ wdg=2 bus={pv_bus}  conn=wye kv=24.9  kva={pot_trafo_pv}    %r=0.95")
#
# dss.text(f"New Transformer.cs_up phases=3 Windings=3 xhl=4.08")
# dss.text(f"~ wdg=1 bus=trafo_cs  conn=wye kV=.8  kva={pot_trafo_pv}   %r=0.95")
# dss.text(f"~ wdg=2 bus={pv_bus}  conn=wye kv=24.9  kva={pot_trafo_pv}    %r=0.95")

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

#
dss.text(f" New TCC_Curve.very_inv npts=15 C_array={C_array_VI} T_array={T_array_VI}")
dss.text(f" New TCC_Curve.ext_inv npts=15 C_array={C_array_EI} T_array={T_array_EI}")
dss.text(f" New TCC_Curve.10K npts=20 C_array={C_array_10K} T_array={T_array_10K}")
dss.text(f" New TCC_Curve.15K npts=20 C_array={C_array_15K} T_array={T_array_15K}")
dss.text(f" New TCC_Curve.25K npts=21 C_array={C_array_25K} T_array={T_array_25K}")


# # #  FuseCurve=Klink RatedCurrent=65
dss.text(f" New Relay.R1 MonitoredObj=Line.SMT_1982441_F MonitoredTerm=1 type=current Phasecurve=very_inv TDPhase=0.5  PhaseTrip=250 GroundTrip=80 TDGround=1 enabled=yes Delay=0.0 debugtrace=yes")
dss.text(f" New Relay.R2_fast MonitoredObj=Line.SMT_299399619_B MonitoredTerm=1 type=current Phasecurve=ext_inv TDPhase=0.01  PhaseTrip=100 GroundTrip=15 TDGround=0.25  enabled=no Delay=0.0 debugtrace=yes")
dss.text(f" New Relay.R2_delayed MonitoredObj=Line.SMT_299399619_B MonitoredTerm=1 type=current Phasecurve=very_inv TDPhase=0.6  PhaseTrip=150 GroundTrip=15 TDGround=0.90 enabled=yes Delay=0.0 debugtrace=yes")


# dss.text(f" New Relay.fuse_10K_F1 MonitoredObj=Line.L4A MonitoredTerm=1 type=current Phasecurve=10K TDPhase=1  PhaseTrip=1 GroundTrip=10 TDGround=1 enabled=yes Delay=0.0 debugtrace=yes")
# # dss.text(f" New Relay.fuse_15K_F2 MonitoredObj=Line.L8 MonitoredTerm=1 type=current Phasecurve=15K TDPhase=1  PhaseTrip=1 GroundTrip=15 TDGround=1 enabled=yes Delay=0.0 debugtrace=yes")
# dss.text(f" New Relay.fuse_10K_F3 MonitoredObj=Line.L10a MonitoredTerm=1 type=current Phasecurve=10K TDPhase=1  PhaseTrip=1 GroundTrip=10 TDGround=1 enabled=yes Delay=0.0 debugtrace=yes")
# dss.text(f" New Relay.fuse_10K_F4 MonitoredObj=Line.L12A MonitoredTerm=1 type=current Phasecurve=10K TDPhase=1  PhaseTrip=1 GroundTrip=10 TDGround=1 enabled=yes Delay=0.0 debugtrace=yes")
# dss.text(f" New Relay.fuse_15K_F5 MonitoredObj=Line.L26A MonitoredTerm=1 type=current Phasecurve=15K TDPhase=1  PhaseTrip=1 GroundTrip=15 TDGround=1 enabled=yes Delay=0.0 debugtrace=yes")
# dss.text(f" New Relay.fuse_15K_F7 MonitoredObj=Line.L28A MonitoredTerm=1 type=current Phasecurve=15K TDPhase=1  PhaseTrip=1 GroundTrip=15 TDGround=1 enabled=yes Delay=0.0 debugtrace=yes")
# dss.text(f" New Relay.fuse_25K_F8 MonitoredObj=Line.L18 MonitoredTerm=1 type=current Phasecurve=25K TDPhase=1  PhaseTrip=1 GroundTrip=25 TDGround=1 enabled=yes Delay=0.0 debugtrace=yes")
# dss.text(f" New Relay.fuse_10K_F9 MonitoredObj=Capacitor.C844 MonitoredTerm=1 type=current Phasecurve=10K TDPhase=1  PhaseTrip=1 GroundTrip=10 TDGround=1 enabled=yes Delay=0.0 debugtrace=yes")
# dss.text(f" New Relay.fuse_10K_F10 MonitoredObj=Capacitor.C848 MonitoredTerm=1 type=current Phasecurve=10K TDPhase=1  PhaseTrip=1 GroundTrip=10 TDGround=1 enabled=yes Delay=0.0 debugtrace=yes")
# dss.text(f" New Relay.fuse_15K_F11 MonitoredObj=Line.L20 MonitoredTerm=1 type=current Phasecurve=15K TDPhase=1  PhaseTrip=1 GroundTrip=15 TDGround=1 enabled=yes Delay=0.0 debugtrace=yes")

dss.text(f"New monitor.current_R1 element=Line.SMT_1982441_F terminal=1 mode=0 ppolar=no")
dss.text(f"New monitor.current_R2_fast element=Line.SMT_299399619_B terminal=1 mode=0 ppolar=no")

dss.solution.dbl_hour = 13

dss.text("New monitor.demand_L1 element=Line.SMT_271769979_B terminal=1 mode=1 ppolar=no")
dss.text("New monitor.demand_L2 element=Line.SMT_299399619_B terminal=1 mode=1 ppolar=no")
dss.text("New monitor.demand_L3 element=Line.SMT_1982441_F terminal=1 mode=1 ppolar=no")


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

pv_bus = 830
# fault_bus = 822
pot_trafo_pv = 3000 #kVA\
f=1
r=0.001

# bus_falta = 'MT4248901544111491PT05'

bus_list = ["Vsource.SOURCE", "Transformer.pv_up", "Generator.PV1","MT4232102344135207PT05","Line.SBT_307630624_F","Line.SBT_31931770_B" ]
GD_list = ["Transformer.pv_up","Transformer.cs_up"]
GD_list = ["Transformer.pv_up"]
bus_GD_list = ['MT4232102344135207PT05','MT425152594414659PT05']
pot_trafos = [ 000.1, 500, 1000, 1500, 2000, 2500, 3000]
# pot_trafos = [ 500, 3000]

dss.solution.dbl_hour = 13

current_IC = 0
source_currents = 0
source_currents = list()


source_currents_angle = 0
source_currents_angle = list()
source_currents_angle = 0
source_currents_angle = list()

dss.text("solve")
# dss.text("Show Voltage Elem")
# dss.text("Show Power Elem")
# dss.text("Plot type=circuit quantity=power")

# dss.text("Set controlmode=time")
current_IC = pot_trafo_pv/4.180/1.73/3
print(current_IC)
# # dss.text("edit Generator.PV1 enabled=no")
# # dss.text(f"New ISource.IPV phases=3 Bus1 = trafo_cs, amps = 837")
# # print(f"Current Source current (A) {current_IC}")
# # dss.text(f"New fault.curto1f phases=3 bus={fault_bus} r=0.0001")
# dss.text("set number=50")
#
#
# dss.text("solve")
# # dss.text("Plot profile phases=all")
#
# dss.text("Show Current Elem")
# dss.text("Show Power Elem")
# dss.text("Show Voltage Elem")
#
# print(f"\nFalta na barra: {fault_bus}")
# print(f"GD na barra: {pv_bus}")
#
#
# dss.text("Export monitors current_R1")
# dss.text("Plot monitor object= current_R1 channels=(7 9 11 )")
# dss.text("Export monitors current_R2_fast")
# dss.text("Plot monitor object= current_R2_fast channels=(7 9 11 )")
#
# dss.text("Export monitors demand_L1")
# dss.text("Plot monitor object= demand_L1 channels=(1 3 5 )")
# dss.text("Export monitors demand_L2")
# dss.text("Plot monitor object= demand_L2 channels=(1 3 5 )")
# dss.text("Export monitors demand_L3")
# dss.text("Plot monitor object= demand_L3 channels=(1 3 5 )")
#
#
#
# pv_currents = 0
# pv_currents_ang = 0
# pv_currents = list()
# pv_currents_ang = list()
#
# # dss.circuit.set_active_element("Transformer.pv_up")
# # pv_currents.append(dss.cktelement.currents_mag_ang[8:14:2])
# # pv_currents_ang.append(dss.cktelement.currents_mag_ang[9:15:2])
# # print(f"Correntes (A) {pv_currents}")
# # print(f"Correntes Ang (A) {pv_currents_ang}")
#
# source_currents = 0
# source_currents_angles = 0
# source_currents = list()
# source_currents_angles = list()
# dss.circuit.set_active_element("Vsource.SOURCE")
# source_currents.append(dss.cktelement.currents_mag_ang[0:6:2])
# source_currents_angles.append(dss.cktelement.currents_mag_ang[1:7:2])
#
# print(f"Correntes SOURCE (A) {source_currents}")
# print(f"Correntes SOURCE ANG (A)  {source_currents_angles}" )
#
# print(f"total power{dss.circuit.total_power}")
#
# print(f"Current Source current (A) {current_IC}")
#
# dss.text("Show eventlog")
# # dss.text("Show Voltage Elem")
# # dss.text("Export eventlog")
#
