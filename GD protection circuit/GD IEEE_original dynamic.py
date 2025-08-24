import random
import py_dss_interface
import pathlib
import matplotlib.pyplot as plt
import numpy as np


dss = py_dss_interface.DSS(r"D:\OpenDSS")
dss_file = r"D:\OpenDSS\IEEETestCases\DG_Protection\DG_Prot_Fdr_edited.dss"
# dss_file = r"D:\OpenDSS\IEEETestCases\34Bus\ieee34Mod2.dss"
dss.text(f"compile [{dss_file}]")

# TCC_curve = r"D:OpenDSS\IEEETestCases\DG_Protection\DSSReports.dss"

#
# set voltagebases=(0.6 12.47 34.5)
# calcv
#
# // set mode=snapshot controlmode=static maxiter=150 toler=0.001
# // solve
#
# // new Fault.Flt bus1=Bm.1 phases=1 r=0.0001 ontime=1 temporary=yes
# // set mode=dynamic controlmode=time time=(0,0) stepsize=0.001667 number=9600
# // solve
#
# edit Recloser.A enabled=no
# edit Recloser.B enabled=no
# edit Recloser.D enabled=no
# edit Fuse.F1 enabled=no
# edit Fuse.F2 enabled=no
# edit Relay.LV enabled=no
#
# new Fault.Flt bus1=Bt phases=3 r=0.0001 temporary=yes
# open transformer.tg 2
# solve

# variables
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
dss.text("set stepsize=1h")
dss.text("set hour=17")

dss.text(f"New XYCurve.MyPvsT npts=4 xarray={curve_x} yarray={curve_y}")
dss.text(f"New XYCurve.MyEff npts=4 xarray={curve_x_eff} yarray={curve_y_eff}")
dss.text(f"New Loadshape.MyIrrad npts=24 interval=1 mult={curve_sun}")
dss.text(f"New Tshape.MyTemp npts=24  interval=1 temp={curve_temp}")
dss.text(f"New PVSystem.PV phases=3 bus1=Bg kV=0.6 kVA=1700 irrad={irrad} Pmpp={pvsystem_power} temperature={T_base} PF=1 %cutin={cut_in} %cutout={cut_out} effcurve=MyEff P-TCurve=MYPvsT Daily=MyIrrad TDaily=MyTemp")

# dss.text(f"new Transformer.Tg phases=3 Windings=3 xhl=5")
# dss.text(f"~ wdg=1 bus=Bg  conn=wye kV=.6 kva=1700   %r=0.95")
# dss.text(f"~ wdg=2 bus=Bt  conn=wye kv=12.47  kva=1700    %r=0.95")


pv_activation = "yes"
dss.text(f"PVSystem.PV.enabled={pv_activation}")

dss.text(f"New monitor.PV_power element=Transformer.Tg terminal=1 mode=1 ppolar=no")
dss.text(f"New monitor.PV_variables element=PVSystem.PV terminal=1 mode=3 ppolar=no")
dss.text(f"New monitor.PV_voltage element=PVSystem.PV terminal=1 mode=0")
# dss.text(f"AddBusMarker bus={pv_bus} color=yellow size=8 code=15")

# new Transformer.pv_up phases=3 Windings=3 xhl=5
# ~ wdg=1 bus=trafo_pv  conn=wye kV=.6 kva=1700   %r=0.95
# ~ wdg=2 bus=Bt  conn=wye kv=12.47  kva=1700    %r=0.95
#
#
#
dss.text(f"new monitor.A element=Line.L1 Terminal=1 residual=yes Mode=32")
dss.text(f"new monitor.B element=Line.L4 Terminal=1 residual=yes Mode=32")
dss.text(f"new monitor.D element=Line.L5 Terminal=1 residual=yes Mode=32")
dss.text(f"new monitor.F1 element=Line.La Terminal=1 Mode=32")
dss.text(f"new monitor.F2 element=Line.Lb Terminal=1 Mode=32")
dss.text(f"new monitor.LV element=Transformer.Tg Terminal=2 residual=yes Mode=32")
dss.text(f"new monitor.Bseq element=Line.L4 Terminal=1 Mode=48")
dss.text(f"new monitor.LVseq element=Transformer.Tg Terminal=2 Mode=48")

dss.text("solve")

dss.text("Show Current Elem")
dss.text("Show Power Elem")

# dss.text("Export monitors demand")
# dss.text("Plot monitor object= demand channels=(1 3 5 )")
# dss.text("Export monitors pv_voltage")
# dss.text("Plot monitor object= pv_voltage channels=(1 3 5 ) bases=[462.277 462.277 462.277]")
# dss.text("Plot monitor object= pv_voltage channels=(9 11 13 )")

dss.text("set mode=snapshot controlmode=static maxiter=150 toler=0.001")

dss.text("solve")

dss.text("new Fault.Flt bus1=Bm.1 phases=1 r=0.0001 ontime=1 temporary=yes")
dss.text("set mode=dynamic controlmode=time time=(0,0) stepsize=0.001667 number=9600")
dss.text("solve")

dss.text("edit Recloser.A enabled=no")
dss.text("edit Recloser.B enabled=no")
dss.text("edit Recloser.D enabled=no")
dss.text("edit Fuse.F1 enabled=no")
dss.text("edit Fuse.F2 enabled=no")
dss.text("edit Relay.LV enabled=no")

dss.text("new Fault.Flt bus1=Bt phases=3 r=0.0001 temporary=yes")
dss.text("open transformer.tg 2")
dss.text("solve")

dss.text("show eventlog")


dss.text("Show Current Elem")
dss.text("Show Power Elem")

