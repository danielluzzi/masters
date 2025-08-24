import random
import py_dss_interface
import pathlib
import matplotlib.pyplot as plt
import numpy as np


dss = py_dss_interface.DSS(r"D:\OpenDSS")
dss_file = r"D:\OpenDSS\IEEETestCases\34Bus\ieee34Mod2.dss"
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

# dss.text(f"set loadmult={load_mult}")

# dss.text("Set Controlmode=ON")
#Force Regulator Transformer taps
dss.text("Transformer.reg1a.wdg=2 Tap=(0.00625  12  * 1 +)") #Tap 12
dss.text("Transformer.reg1b.wdg=2 Tap=(0.00625  5 * 1 +)") #! Tap 5
dss.text("Transformer.reg1c.wdg=2 Tap=(0.00625  5  * 1 +)")  #! Tap 5
dss.text("Transformer.reg2a.wdg=2 Tap=(0.00625  13 * 1 +)")    #! Tap 13
dss.text("Transformer.reg2b.wdg=2 Tap=(0.00625  11 * 1 +)")   # ! Tap 11
dss.text("Transformer.reg2c.wdg=2 Tap=(0.00625  12 * 1 +)")  # ! Tap 12


# dss.text("Set Controlmode=ON")

dss.text("New Energymeter.M1  Line.L1 1")
dss.text("set maxcontroliter=300")
dss.text("solve")
dss.text("Buscoords IEEE34_BusXY.csv")

dss.text("Set MarkTransformers=no")
dss.text("Interpolate")
# dss.text("Plot circuit Power max=2000 y y C1=$00FF0000 1ph=3")

dss.text("New monitor.demand element=Line.L1 terminal=1 mode=1 ppolar=no")

dss.text("New Loadshape.Weekend npts=24 interval=1 mult=[.1 .1 .1 .1 .1 .1 .2 .3 .3 .3 .3 .3 .3 .3 .3 .3 .3 .3 .3 .1 .1 .1 .1 .1 ]")

dss.text("set mode=daily")
dss.text("set number=1")
dss.text("set stepsize=0.1s")
dss.text("set hour=13")


# dss.text("New monitor.PV_power element=Transformer.pv_up terminal=1 mode=1 ppolar=no")
# dss.text("New monitor.PV_variables element=PVSystem.PV terminal=1 mode=3 ppolar=no")
# dss.text("New monitor.PV_voltage element=PVSystem.PV terminal=1 mode=0")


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
# bus_pv = 808

for bus in buses:
    dss.circuit.set_active_bus(bus)
    kV_bus = dss.bus.kv_base
    num_phases = len(dss.bus.nodes)

    if num_phases != 3 and bus != 'sourcebus' and len(bus) < 4:
        buses_no3ph.append(bus)
        bus_voltage_dict[bus] = kV_bus

# print(f"barras não trifásicas {buses_no3ph}")
# print(f"qtd. barras mono ou bifásicas {len(buses_no3ph)}")

for bus in buses:
    dss.circuit.set_active_bus(bus)
    kV_bus = dss.bus.kv_base
    num_phases = len(dss.bus.nodes)

    if num_phases == 3 and bus != 'sourcebus' and len(bus) < 4:
        buses_3ph.append(bus)
        bus_voltage_dict[bus] = kV_bus

# print(f"barras trifásicas {buses_3ph}")
# print(f"qtd. barras trifásicas {len(buses_3ph)}")
# print(f"barra 0 {buses_3ph[0]}")
# print(f"barra 1 {buses_3ph[1]}")


# pv_bus_list = [802, 806, 808, 812, 814, 816]
# pv_bus_list_text = "[802 806 808 812 814]"

dss.text("ClearBusMarkers")

# código para inserção GD em uma barra


# print(f"barras com PV {pv_bus}")
#
# dss.text(f"New XYCurve.MyPvsT npts=4 xarray={curve_x} yarray={curve_y}")
# dss.text(f"New XYCurve.MyEff npts=4 xarray={curve_x_eff} yarray={curve_y_eff}")
# dss.text(f"New Loadshape.MyIrrad npts=24 interval=1 mult={curve_sun}")
# dss.text(f"New Tshape.MyTemp npts=24  interval=1 temp={curve_temp}")
# dss.text(f"New PVSystem.PV phases=3 bus1=trafo_pv kV=0.8 kVA={pot_trafo_pv} irrad={irrad} Pmpp={pvsystem_power} temperature={T_base} PF=1 %cutin={cut_in} %cutout={cut_out} effcurve=MyEff P-TCurve=MYPvsT Daily=MyIrrad TDaily=MyTemp")
#
# dss.text(f"New Transformer.pv_up phases=3 Windings=3 xhl=4.08")
# dss.text(f"~ wdg=1 bus=trafo_pv  conn=wye kV=.8  kva={pot_trafo_pv}   %r=0.95")
# dss.text(f"~ wdg=2 bus={pv_bus}  conn=wye kv=24.9  kva={pot_trafo_pv}    %r=0.95")
#
# pv_activation = "no"
# dss.text(f"PVSystem.PV.enabled={pv_activation}")
#
# dss.text(f"New monitor.PV_power element=Transformer.pv_up terminal=1 mode=1 ppolar=no")
# dss.text(f"New monitor.PV_variables element=PVSystem.PV terminal=1 mode=3 ppolar=no")
# dss.text(f"New monitor.PV_voltage element=PVSystem.PV terminal=1 mode=0")
# dss.text(f"AddBusMarker bus={pv_bus} color=yellow size=8 code=15")

pv_bus = 840
fault_bus = 824


# 500 kW
dss.text(f"New ISource.IPV phases=3 Bus1=trafo_cs, amps = 338.62")
dss.text(f"New Transformer.cs_up phases=3 Windings=3 xhl=4.08")
dss.text(f"~ wdg=1 bus=trafo_cs  conn=wye kV=.8  kva={pot_trafo_pv}   %r=0.95")
dss.text(f"~ wdg=2 bus={pv_bus}  conn=wye kv=24.9  kva={pot_trafo_pv}    %r=0.95")

# dss.text("New monitor.current_PV element=Transformer.pv_up terminal=1 mode=0 ppolar=no")

C_array_VI="[ 1.1 1.3 1.5 2 3 4 5 6 7 8 9 10 20 50 100]"
T_array_VI="[ 93.872 28.9113 16.179 7.0277 2.9423 1.7983 1.3081 1.0513 0.8995 0.8023 0.7361 0.6891 0.5401 0.4988 0.493]"

C_array_EI = "[ 1.1 1.3 1.5 2 3 4 5 6 7 8 9 10 20 50 100]"
T_array_EI = "[ 134.407 40.9913 22.6817 9.5217 3.6467 2.0017 1.2967 0.9274 0.7092 0.5693 0.4742 0.4065 0.1924 0.133 0.1245]"

C_array_15K = "[ 36.85 37 07 37.86 42.6 50.6 66.6 101.79 184.74 287.13 433.95 662.441 1091.08 1667.24 2892.65 17960]"
T_array_15K = "[ 609.02 118.02 19.06 7.15 3.31 1.5 0.59 0.19846 0.09984 0.059715 0.041413 0.031205 0.026512 0.02321 0.015968]"

C_array_25K = "[ 60.52 62.73 70.95 81.85 95.1 115.115 217.22 427.49 662.44 934.42 1374.61 2104.7 3139.84 17960.4]"
T_array_25K = "[ 240.05 28.958 7.72 3.72789 2.2543 1.33487 0.36672 0.113362 0.064045 0.046927 0.036693 0.029892 0.025625 0.016145]"

C_array_VI_plt=[ 1.1, 1.3, 1.5, 2, 3, 4, 5, 6, 7, 8, 9, 10, 20, 50, 100]
T_array_VI_plt=[ 93.872, 28.9113, 16.179, 7.0277, 2.9423, 1.7983, 1.3081, 1.0513, 0.8995 ,0.8023 ,0.7361, 0.6891, 0.5401, 0.4988 ,0.493]
# T_array_VI_plt=T_array_VI_plt.asytpe(float)
T_array_VI_plt_TD=[ 9.3872, 2.89113, 1.6179, .70277, .29423, .17983, .13081, .10513, .08995 ,.08023 ,.07361, .06891, .05401, .04988 ,.0493]

C_array_K_plt=[ 2, 2.2, 3, 4, 6, 30]
T_array_K_plt=[ 300, 20, 4, 1.3, 0.41, 0.02]

# 15
C_array_15K_plt=[ 36.85, 37.07, 37.86, 42.6, 50.6, 66.6 ,101.79, 184.74, 287.13, 433.95, 662.441, 1091.08, 1667.24 ,2892.65, 17960]
T_array_15K_plt=[  609.02, 118.02, 19.06, 7.15, 3.31, 1.5 ,0.59, 0.19846, 0.09984, 0.059715, 0.041413, 0.031205 ,0.026512 ,0.02321, 0.015968]

# 14
C_array_25K_plt= [ 60.52, 62.73, 70.95, 81.85, 95.1 ,115.115, 217.22, 427.49, 662.44, 934.42 ,1374.61, 2104.7, 3139.84, 17960.4]
T_array_25K_plt= [ 240.05, 28.958, 7.72, 3.72789, 2.2543, 1.33487, 0.36672, 0.113362, 0.064045, 0.046927, 0.036693 ,0.029892, 0.025625, 0.016145]

C_array_I_plt=[ 1.1, 1.3, 1.5, 2, 3, 4, 5, 6, 7, 8, 9, 10, 20, 50, 100]
T_array_I_plt=[ 27.1053, 9.9029, 6.439, 3.8032, 2.4322 ,1.9458, 1.6883, 1.5255, 1.4117, 1.3267 ,1.2604, 1.2068, 0.9481, 0.7468 ,0.6478]

C_array_EI_plt = [ 1.1, 1.3, 1.5, 2, 3, 4, 5, 6, 7, 8, 9, 10, 20, 50, 100]
T_array_EI_plt = [ 134.407, 40.9913, 22.6817, 9.5217, 3.6467, 2.0017, 1.2967, 0.9274, 0.7092, 0.5693, 0.4742, 0.4065, 0.1924, 0.133, 0.1245]


# plt.plot(C_array_VI_plt, T_array_VI_plt, label="VI")
plt.plot(C_array_VI_plt, T_array_VI_plt_TD, label="VI TD=0.1")
plt.plot(C_array_15K_plt, T_array_15K_plt, label="15K")
plt.plot(C_array_25K_plt, T_array_25K_plt, label="25K")
# plt.plot(C_array_I_plt, T_array_I_plt, label="I")
plt.plot(C_array_EI_plt, T_array_EI_plt, label="EI")

plt.xscale('log',base=10)
plt.yscale('log',base=10)
plt.xlabel('I (A)')
plt.ylabel('t (s)')
plt.legend()

# plt.show()

dss.text(f" New TCC_Curve.very_inv npts=15 C_array={C_array_VI} T_array={T_array_VI}")
dss.text(f" New TCC_Curve.ext_inv npts=15 C_array={C_array_EI} T_array={T_array_EI}")
dss.text(f" New TCC_Curve.15K npts=15 C_array={C_array_15K} T_array={T_array_15K}")
dss.text(f" New TCC_Curve.25K npts=14 C_array={C_array_25K} T_array={T_array_25K}")


# #  FuseCurve=Klink RatedCurrent=65
dss.text(f" New Relay.R1 MonitoredObj=Line.L1 MonitoredTerm=1 type=current Phasecurve=very_inv TDPhase=0.5  PhaseTrip=80 GroundTrip=20 TDGround=1 enabled=yes Delay=0.0 debugtrace=yes")
dss.text(f" New Relay.R2_fast MonitoredObj=Line.L14a MonitoredTerm=1 type=current Phasecurve=ext_inv TDPhase=0.01  PhaseTrip=50 GroundTrip=15 TDGround=0.25  enabled=yes Delay=0.0 debugtrace=yes")
dss.text(f" New Relay.R2_delayed MonitoredObj=Line.L14a MonitoredTerm=1 type=current Phasecurve=very_inv TDPhase=0.6  PhaseTrip=50 GroundTrip=15 TDGround=0.90 enabled=yes Delay=0.0 debugtrace=yes")
dss.text(f" New Relay.fuse_25k_834 MonitoredObj=Line.L18 MonitoredTerm=1 type=current Phasecurve=25K TDPhase=1  PhaseTrip=1 GroundTrip=15 TDGround=1 enabled=yes Delay=0.0")
dss.text(f" New Relay.fuse_15k_836 MonitoredObj=Line.L20 MonitoredTerm=1 type=current Phasecurve=25K TDPhase=1  PhaseTrip=1 GroundTrip=15 TDGround=1 enabled=yes Delay=0.0 debugtrace=yes")
dss.text(f" New Relay.fuse_15k_816 MonitoredObj=Line.L8 MonitoredTerm=1 type=current Phasecurve=15K TDPhase=1  PhaseTrip=1 GroundTrip=15 TDGround=1 enabled=yes Delay=0.0 debugtrace=yes")


dss.text(f"New monitor.current_R1 element=Line.L14a terminal=1 mode=0 ppolar=no")
dss.text(f"New monitor.current_R2_fast element=Line.L14a terminal=1 mode=0 ppolar=no")

# dss.text("solve mode=DIRECT")
dss.solution.dbl_hour = 13

dss.text("solve")

pv_currents = 0
pv_currents_ang = 0
pv_currents = list()
pv_currents_ang = list()

print(f"GD na barra: {pv_bus}")

dss.circuit.set_active_element("Transformer.cs_up")
pv_currents.append(dss.cktelement.currents_mag_ang[8:14:2])
pv_currents_ang.append(dss.cktelement.currents_mag_ang[9:15:2])
print(f"Correntes (A) {pv_currents}")
print(f"Correntes Ang (A) {pv_currents_ang}")

source_currents = 0
source_currents_angles = 0
source_currents = list()
source_currents_angles = list()
dss.circuit.set_active_element("Vsource.SOURCE")
source_currents.append(dss.cktelement.currents_mag_ang[0:6:2])
source_currents_angles.append(dss.cktelement.currents_mag_ang[1:7:2])

print(f"Correntes SOURCE (A) {source_currents}")
print(f" Correntes SOURCE ANG (A)  {source_currents_angles}" )

dss.text("Show Current Elem")

dss.circuit.buses_vmag_pu
vmax = max(dss.circuit.buses_vmag_pu)
vmin = min(dss.circuit.buses_vmag_pu)
feederhead_kW = -1*dss.circuit.total_power[0]
feederhead_kvar = -1*dss.circuit.total_power[1]
dss.circuit.total_power

# print(f"feeder kvar {feederhead_kvar}")
print(f"total power{dss.circuit.total_power}")
# dss.solution.dbl_hour = 13

dss.text(f"Edit ISource.IPV phases=3 Bus1=trafo_cs, amps = 0")
dss.text(f"New ISource.IPV_fault phases=3 Bus1 = trafo_cs, amps = 406.34, angle=-119.6")

dss.text("Set controlmode=time")

dss.text(f"New fault.curto1f phases=1 bus={fault_bus}.3 r=0.00001")
# dss.solution.dbl_hour = 13
# dss.solution.dbl_second = 10
dss.text("set number=30")


dss.text("solve")

print(f"\nFalta na barra: {fault_bus}")

dss.text("Export monitors demand")
dss.text("Plot monitor object= demand channels=(1 3 5 )")
# dss.text("Export monitors demand")
# dss.text("Plot monitor object= demand channels=(9 11 13 )")
# dss.text("Export monitors current_PV")
# dss.text("Plot monitor object= current_PV channels=(9 11 13 )")
dss.text("Export monitors current_R1")
dss.text("Plot monitor object= current_R1 channels=(7 9 11 )")
dss.text("Export monitors current_R2_fast")
dss.text("Plot monitor object= current_R2_fast channels=(7 9 11 )")


# dss.text(f"New monitor.current_R1 element=Re/nt=Relay.R2_fast terminal=1 mode=0 ppolar=no")

dss.circuit.buses_vmag_pu
vmax = max(dss.circuit.buses_vmag_pu)
vmin = min(dss.circuit.buses_vmag_pu)
feederhead_kW = -1*dss.circuit.total_power[0]
feederhead_kvar = -1*dss.circuit.total_power[1]
dss.circuit.total_power



plt.plot(2,4)
plt.plot(1,5)
#
# print(f"barras {mv_buses}")
# print(f"qtd barras{len(dss.circuit.buses_vmag_pu)}")
# dss.text("show taps")


dss.text("Plot profile phases=all")
dss.text("Show Current Elem")
dss.text("Show Power Elem")
# dss.text("Visualize Currents Fault.curto3f")
# dss.text("export monitors all")

pv_currents = 0
pv_currents_ang = 0
pv_currents = list()
pv_currents_ang = list()

dss.circuit.set_active_element("Transformer.cs_up")
pv_currents.append(dss.cktelement.currents_mag_ang[8:14:2])
pv_currents_ang.append(dss.cktelement.currents_mag_ang[9:15:2])
print(f"Correntes (A) {pv_currents}")
print(f"Correntes Ang (A) {pv_currents_ang}")

source_currents = 0
source_currents_angles = 0
source_currents = list()
source_currents_angles = list()
dss.circuit.set_active_element("Vsource.SOURCE")
source_currents.append(dss.cktelement.currents_mag_ang[0:6:2])
source_currents_angles.append(dss.cktelement.currents_mag_ang[1:7:2])

print(f"Correntes SOURCE (A) {source_currents}")
print(f"Correntes SOURCE ANG (A)  {source_currents_angles}" )

# print(f"feeder kvar {feederhead_kvar}")
print(f"total power{dss.circuit.total_power}")

dss.text("Show eventlog")
# export eventlog


dss.text(f"Edit Fault.curto1f R=1000000")
dss.text(f"Edit ISource.IPV phases=3 Bus1=trafo_cs, amps = 676.83")
dss.text(f"Edit ISource.IPV_fault amps = 0")


dss.circuit.set_active_element("Transformer.cs_up")
pv_currents.append(dss.cktelement.currents_mag_ang[8:14:2])
pv_currents_ang.append(dss.cktelement.currents_mag_ang[9:15:2])
print(f"Correntes (A) {pv_currents}")
print(f"Correntes Ang (A) {pv_currents_ang}")
dss.circuit.set_active_element("Vsource.SOURCE")
source_currents.append(dss.cktelement.currents_mag_ang[0:6:2])
source_currents_angles.append(dss.cktelement.currents_mag_ang[1:7:2])
print(f"Correntes SOURCE (A) {source_currents}")
print(f"Correntes SOURCE ANG (A)  {source_currents_angles}" )
dss.text("set number=30")

dss.text("solve")

dss.text(f"Edit Fault.curto1f R=0.00001")
dss.text(f"Edit ISource.IPV amps = 0")
dss.text(f"Edit ISource.IPV_fault amps = 812.2, angle=-119.6")

dss.text("set number=30")
dss.text("solve")


dss.circuit.set_active_element("Transformer.cs_up")
pv_currents.append(dss.cktelement.currents_mag_ang[8:14:2])
pv_currents_ang.append(dss.cktelement.currents_mag_ang[9:15:2])
print(f"Correntes (A) {pv_currents}")
print(f"Correntes Ang (A) {pv_currents_ang}")
dss.circuit.set_active_element("Vsource.SOURCE")
source_currents.append(dss.cktelement.currents_mag_ang[0:6:2])
source_currents_angles.append(dss.cktelement.currents_mag_ang[1:7:2])
print(f"Correntes SOURCE (A) {source_currents}")
print(f"Correntes SOURCE ANG (A)  {source_currents_angles}" )

dss.text("Show eventlog")
dss.text("export monitors all")

