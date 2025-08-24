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
dss_file = r"C:\Users\Daniel\Masters\venv\BDGD3\bdgd2opendss-master\dss_models_output\RPIL1308\Master__202212391_RPIL1308_--MBS-1P----.dss"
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

# random.seed(location)

mv_buses = list()
buses_no3ph = list()
buses_3ph = list()
bus_voltage_dict = dict()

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
# fault_bus = 822
pot_trafo_pv = 2500 #kVA\


dss.text(f"New Generator.PV1 phases=3 bus=trafo_pv kva={pot_trafo_pv} kw={pot_trafo_pv} kV=.8 model=1 basefreq=60 PF=1 Vminpu=0.888")
dss.text(f"New Transformer.pv_up phases=3 Windings=3 xhl=4.08")
dss.text(f"~ wdg=1 bus=trafo_pv  conn=wye kV=.8  kva={pot_trafo_pv}   %r=0.95")
dss.text(f"~ wdg=2 bus={pv_bus}  conn=wye kv=13.8  kva={pot_trafo_pv}    %r=0.95")

dss.text(f"New Transformer.cs_up phases=3 Windings=3 xhl=4.08")
dss.text(f"~ wdg=1 bus=trafo_cs  conn=wye kV=.8  kva={pot_trafo_pv}   %r=0.95")
dss.text(f"~ wdg=2 bus={pv_bus}  conn=wye kv=13.8  kva={pot_trafo_pv}    %r=0.95")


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
p=0
i=0
n=0
q=0

pv_bus = 'MT410622414270928PI08'
# fault_bus = 822
pot_trafo_pv = 3000 #kVA\
f=1
r=0.001
bus_falta = ('MT4106228442378923PI08')

# bus_list = ["Vsource.SOURCE", "Transformer.pv_up", "Generator.PV1","Line.SMT_1387003_F","Line.SMT_806938_B","Line.SMT_1434708_B","Line.SMT_60744972_F","Line.SMT_1079126_B","Line.SMT_1471147_F","Line.SMT_1141555_F","Line.SMT_2077913_F","Line.SMT_1691811_F","Line.SMT_2620562_F","Line.SMT_1687441_F","Line.SMT_1510988_F","Line.SMT_646655_F","Line.SMT_2025425_F","Line.SMT_1623648_F","Line.SMT_1389570_F","Line.SMT_136435886_B","Line.SMT_806938_B","Line.SMT_26689704_F","Line.SMT_235604684_F"]
# bus_list = ["Vsource.SOURCE", "Generator.PV1","Line.SMT_1387003_F","Line.SMT_806938_B","Line.SMT_1434708_B","Line.SMT_60744972_F","Line.SMT_1079126_B","Line.SMT_1471147_F","Line.SMT_1141555_F","Line.SMT_2077913_F","Line.SMT_1691811_F","Line.SMT_2620562_F","Line.SMT_1687441_F","Line.SMT_1510988_F","Line.SMT_646655_F","Line.SMT_2025425_F","Line.SMT_1623648_F","Line.SMT_1389570_F","Line.SMT_136435886_B","Line.SMT_806938_B","Line.SMT_26689704_F","Line.SMT_235604684_F"]
bus_list = ["Vsource.SOURCE", "Transformer.pv_up", "Generator.PV1","Line.SMT_2485797_F","Line.SMT_2126722_F","Line.SMT_230624607_B","Line.SMT_268458746_F"]

# bus_list = ["Vsource.SOURCE", "MT4232102344135207PT05","Line.SBT_307630624_F","Line.SBT_31931770_B"]
voltage_list=['sourcebus','trafo_pv', 'pv_up_3', 'trafo_cs', 'cs_up_3','MT131261040ID','MT131745580ID','MT131745671ID','MT134519518ID','MT192057918ID','MT194782106ID','MT199731518ID','MT199731623ID','MT201266863ID','MT204683032ID','MT209333688ID','MT322197184ID','MT322817525ID','MT336435530ID','MT337662016ID','MT347700808ID','MT360879095ID','MT3880743ID','MT3881166ID','MT3881337ID','MT3881753ID','MT3882473ID','MT3882579ID','MT3882839ID','MT3883302ID','MT3883519ID','MT3883632ID','MT3883729ID','MT3883880ID','MT3884211ID','MT3885463ID','MT3885640ID','MT3886557ID','MT3889188ID','MT3889667ID','MT3890172ID','MT3891717ID','MT3892911ID','MT3894028ID','MT3894140ID','MT3895213ID','MT3896255ID','MT3897082ID','MT3897389ID','MT3897489ID','MT3898490ID','MT3899608ID','MT3899935ID','MT3899943ID','MT3900173ID','MT3900388ID','MT3901967ID','MT3902000ID','MT3902247ID','MT3902468ID','MT3902677ID','MT3902834ID','MT3902988ID','MT3903298ID','MT3903631ID','MT3904499ID','MT3905425ID','MT3905803ID','MT3906319ID','MT3906652ID','MT3906714ID','MT3906859ID','MT4063557ID','MT56616390ID','MT71971795ID','MT3896097ID','MT3005935693032577PL04','MT3006406793025226PL04','MT300640829302523PL04','MT300640829302523PL04','MT3006416393025253PL04','MT3006416393025253PL04','MT3006816893026415PL04','MT3099518493348311PL04','MT30063993042885PL04','MT3016921393196972PL04','MT3083288693408479PL04','MT303511293278511PL04','MT3012879693250266PL04','MT3026205993411555PL04','MT304043793030677PL04','MT3040798894258532PL04','MT3044401393441973PL04','MT3045691393261073PL04','MT3052761493480073PL04','MT3066190693717758PL04','MT3094768193844983PL04','MT3117116693924069PL04','MT3122841594072175PL04','MT198191836ID','MT30063993042885PL04','MT3881729ID','MT209379054ID']
voltage_list=['sourcebus','trafo_pv', 'pv_up_3', 'trafo_cs', 'cs_up_3','MT413775942816578PI08','MT4124261542731531PI08','MT410622414270928PI08']

GD_list = ["Transformer.pv_up","Transformer.cs_up"]
# GD_list = ["Transformer.pv_up"]
# bus_GD_list = ['MT4213466344035451PT05','MT4195528543907766PT05','MT4228463144117612PT05','MT4228463144117612PT05','MT424736164429225PT05','MT4249066844340256PT05','MT426366444313429PT05','MT4259433844288394PT05','MT4255007244185133PT05','MT4249198944104542PT05']
bus_GD_list = ['MT3099518493348311PL04','MT30063993042885PL04','MT3016921393196972PL04','MT3083288693408479PL04','MT303511293278511PL04']
bus_GD_list = ['MT3099518493348311PL04','MT303511293278511PL04','MT3083288693408479PL04','MT3016921393196972PL04','MT30063993042885PL04']
bus_GD_list = ['MT30063993042885PL04','MT303511293278511PL04','MT3083288693408479PL04','MT3016921393196972PL04','MT3099518493348311PL04']
bus_GD_list = ['MT413775942816578PI08','MT4124261542731531PI08','MT410622414270928PI08']
# bus_GD_list = ['MT413775942816578PI08']

# bus_GD_list = ['MT3099518493348311PL04']
pot_trafos = [ 000.1, 500, 1000, 1500, 2000, 2500, 3000]
# pot_trafos = [500]
# pot_trafos = [ 000.1, 1500,  3000]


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
        # print(f"current buses pre fault {current_element}")

        for o in GD_list:
            dss.circuit.set_active_element(o)
            current_element.append(pv_bus)
            current_element.append(pot_trafo_pv)
            current_element.append(stage)
            current_element.append(dss.cktelement.name)
            current_element.append(dss.cktelement.currents_mag_ang[8:14:2])
        # print(f"current GD pre fault {current_element}")

        dss.text("Set controlmode=time")
        dss.text("Set stepsize=0.001s")

        current_IC = pot_trafo_pv / 1.73 / 3 * 3.682 * 1.5 * 0.759179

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
        # print("corrente fonte corrente")
        # print(dss.cktelement.currents_mag_ang[0:6:2])

        dss.circuit.set_active_element('Fault.curto')
        dss.text(f"edit Fault.curto enabled=yes")
        # print("corrente falta")
        # print(dss.cktelement.currents_mag_ang[0:6:2])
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
        # print(f"current buses pos fault {current_element}")

        for q in GD_list:
            dss.circuit.set_active_element(q)
            current_element.append(pv_bus)
            current_element.append(pot_trafo_pv)
            current_element.append(stage)
            current_element.append(dss.cktelement.name)
            current_element.append(dss.cktelement.currents_mag_ang[8:14:2])
        # print(f"current GD post fault {current_element}")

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

i=0
records_current = [
    current_element[i:i+5]
    for i in range(0, len(current_element), 5)
]

df_current = pd.DataFrame(records_current, columns=['pv_bus', 'pot_trafo_pv', 'stage', 'element', 'current_values'])

df_current[['Current A', 'Current B', 'Current C']] = pd.DataFrame(
    df_current['current_values'].tolist(), index=df_current.index
)
df_current = df_current.drop(columns=['current_values'])
df_current[['Current A', 'Current B', 'Current C']] = df_current[['Current A', 'Current B', 'Current C']].round(2)
df_current['Max Current'] = df_current[['Current A', 'Current B', 'Current C']].max(axis=1)
df_current['Max Current'] = df_current['Max Current'].round(2)
df_current['Min Current'] = df_current[['Current A', 'Current B', 'Current C']].min(axis=1)
df_current['Min Current'] = df_current['Min Current'].round(2)
# Export to Excel'
df_current.to_excel(
    fr"C:\Users\Daniel\Documents\Mestrado\2024-2025\Simulações\RPIL1308\RPIL1308_14_Fault_{bus_falta}_{time}.xlsx",
    index=False
)

