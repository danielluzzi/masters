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

# TCC_curve = r"D:\OpenDSS\IEEETestCases\34Bus\TCC_Curve.dss"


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
# dss.text("Transformer.reg1a.wdg=2 Tap=(0.00625  12  * 1 +)") #Tap 12
# dss.text("Transformer.reg1b.wdg=2 Tap=(0.00625  5 * 1 +)") #! Tap 5
# dss.text("Transformer.reg1c.wdg=2 Tap=(0.00625  5  * 1 +)")  #! Tap 5
# dss.text("Transformer.reg2a.wdg=2 Tap=(0.00625  13 * 1 +)")    #! Tap 13
# dss.text("Transformer.reg2b.wdg=2 Tap=(0.00625  11 * 1 +)")   # ! Tap 11
# dss.text("Transformer.reg2c.wdg=2 Tap=(0.00625  12 * 1 +)")  # ! Tap 12


current_element = 0
current_element = list()
power_element = 0
power_element = list()
voltage_element = 0
voltage_element = list()
k=0

# dss.text("New Energymeter.M1  Line.L1 1")
dss.text("set maxcontroliter=1000")
# dss.text("Set Voltagebases = [0.22 0.24 0.8 13.8]")


# dss.text("Buscoords IEEE34_BusXY.csv")

# dss.text("Set MarkTransformers=no")
# dss.text("Interpolate")

# EXCLUDED ON 29/06
# dss.text("New monitor.demand element=Line.L1 terminal=1 mode=1 ppolar=no")
#
# dss.text("New Loadshape.Weekend npts=24 interval=1 mult=[.1 .1 .1 .1 .1 .1 .2 .3 .3 .3 .3 .3 .3 .3 .3 .3 .3 .3 .3 .1 .1 .1 .1 .1 ]")


dss.text("set mode=daily")
dss.text("set number=1")
dss.text("set stepsize=1h")
dss.text("set hour=14")
dss.text("set maxcontroliter=1000")

dss.text("solve")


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

# TRY LATER TO IDENTIFY NUMBER OF 3# BUSES
for bus in buses:
    dss.circuit.set_active_bus(bus)
    kV_bus = dss.bus.kv_base
    num_phases = len(dss.bus.nodes)
    bus.strip().upper().startswith("MT")

    if num_phases != 3 and bus != 'sourcebus' and bus.strip().upper().startswith("MT"):
        buses_no3ph.append(bus)
        bus_voltage_dict[bus] = kV_bus

# print(f"barras não trifásicas {buses_no3ph}")
# print(f"qtd. barras mono ou bifásicas {len(buses_no3ph)}")

for bus in buses:
    dss.circuit.set_active_bus(bus)
    kV_bus = dss.bus.kv_base
    num_phases = len(dss.bus.nodes)

    if num_phases == 3 and bus != 'sourcebus'and bus.strip().upper().startswith("MT"):
        buses_3ph.append(bus)
        bus_voltage_dict[bus] = kV_bus

# print(f"barras trifásicas {buses_3ph}")
print(f"qtd. barras trifásicas {len(buses_3ph)}")
# print(f"barra 0 {buses_3ph[0]}")
# print(f"barra 1 {buses_3ph[1]}")

# ---------------------------
# dss.text("ClearBusMarkers")
#
pv_bus = 'MT4232102344135207PT05'
# fault_bus = 824

# o transformador não está funcionando com o modelo 7, apenas com o modelo 1.

pot_trafo_pv = 3000 #kVA
dss.text(f"New Generator.PV1 phases=3 bus=trafo_pv_1 kva={pot_trafo_pv} kw={pot_trafo_pv} kV=0.8 model=1 basefreq=60 PF=1 Vminpu=0.8333")
# dss.text(f"New Transformer.pv_up phases=3 Windings=3 xhl=4.08")


# # test Isource trafo Genador
# current_IC = pot_trafo_pv/4.667/1.73/3
# dss.text(f"New ISource.IPV phases=3 Bus = trafo_pv_1, amps ={current_IC}, enabled=yes")
# print(f"Current Source calculada (A) {current_IC}")



dss.text(f"New Transformer.pv_up phases=3 Windings=3 xhl=4.08")
dss.text(f"~ wdg=1 bus=trafo_pv_1  conn=wye kV=.8 kva={pot_trafo_pv}   %r=0.95")
dss.text(f"~ wdg=2 bus={pv_bus}  conn=wye kV=13.8 kva={pot_trafo_pv}    %r=0.95")

dss.text(f"New Transformer.cs_up phases=3 Windings=3 xhl=4.08")
dss.text(f"~ wdg=1 bus=trafo_cs  conn=wye kV=.8  kva={pot_trafo_pv}   %r=0.95")
dss.text(f"~ wdg=2 bus={pv_bus}  conn=wye kv=13.8  kva={pot_trafo_pv}    %r=0.95")

# dss.text("New monitor.demand_PV element=Transformer.pv_up terminal=1 mode=1 ppolar=no")
#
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

#
# # plt.plot(C_array_VI_plt, T_array_VI_plt, label="VI")
# plt.plot(C_array_VI_plt, T_array_VI_plt_TD, label="VI TD=0.1")
# plt.plot(C_array_15K_plt, T_array_15K_plt, label="15K")
# plt.plot(C_array_25K_plt, T_array_25K_plt, label="25K")
# # plt.plot(C_array_I_plt, T_array_I_plt, label="I")
# plt.plot(C_array_EI_plt, T_array_EI_plt, label="EI")
#
# plt.xscale('log',base=10)
# plt.yscale('log',base=10)
# plt.xlabel('I (A)')
# plt.ylabel('t (s)')
# plt.legend()
#
# # plt.show()
#
# dss.text(f" New TCC_Curve.very_inv npts=15 C_array={C_array_VI} T_array={T_array_VI}")
# dss.text(f" New TCC_Curve.ext_inv npts=15 C_array={C_array_EI} T_array={T_array_EI}")
# dss.text(f" New TCC_Curve.15K npts=15 C_array={C_array_15K} T_array={T_array_15K}")
# dss.text(f" New TCC_Curve.25K npts=14 C_array={C_array_25K} T_array={T_array_25K}")
#


# -----------------------------


# dss.text("solve mode=snap")

dss.text("solve")

# dss.text("Plot profile phases=all")
dss.text("Show Current Elem")
dss.text("Show Power Elem")
# dss.text("Show Voltage LL")


current_IC = pot_trafo_pv/1.73/3*3.682
dss.text(f"New ISource.IPV phases=3 Bus1 = trafo_cs, amps = 837")
print(f"Current Source calculada (A) {current_IC}")


# dss.circuit.set_active_element("Transformer.pv_up")
# source_currents.append(dss.cktelement.currents_mag_ang[0:6:2])
# source_currents_angle.append(dss.cktelement.currents_mag_ang[1])
# dss.text(f"New ISource.IPV phases=3 Bus1=trafo_cs, amps ={current_IC}")
# # dss.circuit.set_active_element("Fault.curto")
# print(dss.cktelement.currents_mag_ang[0:6:2])

source_currents = 0
source_currents = list()
source_currents_angle = 0
source_currents_angle = list()
dss.circuit.set_active_element("Transformer.pv_up")
source_currents.append(dss.cktelement.currents_mag_ang[0:6:2])
source_currents_angle.append(dss.cktelement.currents_mag_ang[1])
print(source_currents_angle)

dss.circuit.set_active_element('Generator.PV1')
dss.text("edit Generator.PV1 enabled=no")
dss.circuit.set_active_element('ISource.IPV')
dss.text(f"edit ISource.IPV phases=3 Bus1 = trafo_cs, amps ={current_IC}, ang={source_currents_angle} enabled=yes")
print("corrente fonte corrente")
print(dss.cktelement.currents_mag_ang[0:6:2])


dss.text("solve")

# dss.text("Plot profile phases=all")
dss.text("Show Current Elem")
dss.text("Show Power Elem")


# dss.text(f"New fault.curto3f phases=3 bus={fault_bus} r=0.0001")

# dss.text("solve")


# ----------------------
# ORIGINAL

dss.circuit.buses_vmag_pu
vmax = max(dss.circuit.buses_vmag_pu)
vmin = min(dss.circuit.buses_vmag_pu)
feederhead_kW = -1*dss.circuit.total_power[0]
feederhead_kvar = -1*dss.circuit.total_power[1]
dss.circuit.total_power

pv_currents = 0
pv_currents_ang = 0
pv_currents = list()
pv_currents_ang = list()

dss.circuit.set_active_element("Transformer.pv_up")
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

# dss.text("Show Current Elem")

dss.circuit.buses_vmag_pu
vmax = max(dss.circuit.buses_vmag_pu)
vmin = min(dss.circuit.buses_vmag_pu)
feederhead_kW = -1*dss.circuit.total_power[0]
feederhead_kvar = -1*dss.circuit.total_power[1]
dss.circuit.total_power
# print(f"potencia feeder {feederhead_kW}")
# # print(f"lista buses {buses}")
# print(f"buses vmag pu{dss.circuit.buses_vmag_pu}")
#
# print(f"feeder kvar {feederhead_kvar}")
print(f"total power{dss.circuit.total_power}")

plt.plot(2,4)
plt.plot(1,5)

# print(f"barras {mv_buses}")
# print(f"qtd barras{len(dss.circuit.buses_vmag_pu)}")

# print(f"Falta na barra: NO FAULT")
# print(f"GD na barra: {pv_bus} {pot_trafo_pv} kW")



#
# df3=pd.DataFrame(voltage_list)
# df4=pd.DataFrame(voltage_element)
# df5=pd.concat([df3,df4])
#
#
# dss.circuit.buses_vmag_pu
# vmax = max(dss.circuit.buses_vmag_pu)
# vmin = min(dss.circuit.buses_vmag_pu)
# feederhead_kW = -1*dss.circuit.total_power[0]
# feederhead_kvar = -1*dss.circuit.total_power[1]
# dss.circuit.total_power
#
df = pd.DataFrame({'Current':current_element})
df1 = pd.DataFrame({'Power':power_element})
#
#
# df2 = pd.concat([df, df1])
# df6 = pd.concat([df2, df5])
#
#
# df2 = pd.concat([df, df1])
# df6 = pd.concat([df2, df5])
#
# df6.head()
#
# #df6.to_excel(fr"C:\Users\Daniel\Documents\Mestrado\2024-2025\Simulações\NO_FAULT_PV_in_{pv_bus}_pot_{pot_trafo_pv}.xlsx", index=False)
#

# #APPLICATION TO df
# df_column = df.iloc[:, 0]
#
# # STEP 2: Separate even and odd rows into elements and current_values
# elements = df_column[::2].reset_index(drop=True)         # Even rows: element names
# currents = df_column[1::2].reset_index(drop=True)        # Odd rows: current values
#
# # STEP 3: Build initial DataFrame
# df_clean = pd.DataFrame({
#     'element': elements,
#     'current_values': currents
# })
#
# # STEP 4: Clean and parse current_values safely
# def safe_parse(val):
#     if isinstance(val, str):
#         try:
#             val = ast.literal_eval(val)
#         except Exception:
#             return None
#     return val if isinstance(val, list) and len(val) == 3 else None
#
# df_clean['current_values'] = df_clean['current_values'].apply(safe_parse)
#
# # STEP 5: Drop invalid rows
# df_clean = df_clean.dropna(subset=['current_values']).reset_index(drop=True)
#
# # STEP 6: Expand the current_values list into separate columns
# df_clean[['Current A', 'Current B', 'Current C']] = pd.DataFrame(df_clean['current_values'].to_list(), index=df_clean.index)
#
# # STEP 7: Drop the original list column (optional)
# df_clean = df_clean.drop(columns=['current_values'])
# df=df_clean
#
#
# #APPLICATION TO df
# df_column = df1.iloc[:, 0]
#
# # STEP 2: Separate even and odd rows into elements and current_values
# elements = df_column[::2].reset_index(drop=True)         # Even rows: element names
# currents = df_column[1::2].reset_index(drop=True)        # Odd rows: current values
#
# # STEP 3: Build initial DataFrame
# df_clean = pd.DataFrame({
#     'element': elements,
#     'current_values': currents
# })
# df_clean['current_values'] = df_clean['current_values'].apply(safe_parse)
# df_clean = df_clean.dropna(subset=['current_values']).reset_index(drop=True)
# df_clean[['Power A', 'Power B', 'Power C']] = pd.DataFrame(df_clean['current_values'].to_list(), index=df_clean.index)
# df_clean = df_clean.drop(columns=['current_values'])
# df1 = df_clean
#
#
# df_combined = pd.concat([df, df1], axis=1)
# df_combined.to_excel(fr"C:\Users\Daniel\Documents\Mestrado\2024-2025\Simulações\RPIL\C_P_NO_FAULT_PV_in_{pv_bus}_pot_{pot_trafo_pv}.xlsx", index=False)
#

# DAQUI PRA BAIXO NÃO LEMBRO SE FUNCIONA

# data = df5.iloc[:, 0]
# # Total elements per case
# n = 39
# # Extract element names from the first n rows
# elements = data[:n].reset_index(drop=True)
# # Prepare the results: each block of n rows after the first is a case
# cases = [
#     data[i * n:(i + 1) * n].reset_index(drop=True)
#     for i in range(1, len(data) // n)
# ]
# # Combine everything into a new DataFrame
# df_result = pd.DataFrame({'element': elements})
# # Add each case as a new column
# for idx, case_data in enumerate(cases):
#     df_result[f'case {idx}'] = case_data
#
# df_result.to_excel(fr"C:\Users\Daniel\Documents\Mestrado\2024-2025\Simulações\RPIL\Voltage_NO_FAULT_PV_in_{pv_bus}_pot_{pot_trafo_pv}.xlsx", index=False)
#
