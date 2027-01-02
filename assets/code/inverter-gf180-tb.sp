* Delay of the inverter taken from its layout. Needs inv.spice from Magic.
* Change /home/you/.ciel in the next two lines to the folder of your PDK.
* Run: ngspice -b inverter-gf180-tb.sp
.include /home/you/.ciel/gf180mcuD/libs.tech/ngspice/design.ngspice
.lib /home/you/.ciel/gf180mcuD/libs.tech/ngspice/sm141064.ngspice typical
.include inv.spice
vdd vdd 0 3.3
va a 0 pulse(0 3.3 1n 50p 50p 2n 4n)
x1 a y 0 vdd inv
cl y 0 10f
.control
tran 1p 5n
meas tran fall_delay trig v(a) val=1.65 rise=1 targ v(y) val=1.65 fall=1
meas tran rise_delay trig v(a) val=1.65 fall=1 targ v(y) val=1.65 rise=1
quit
.endc
.end
