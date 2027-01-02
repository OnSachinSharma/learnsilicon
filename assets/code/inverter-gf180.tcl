# Inverter in GF180MCU, drawn by commands. Run: magic -dnull -noconsole inverter-gf180.tcl
drc style drc(full)
proc p {x1 y1 x2 y2 t} { box values ${x1}um ${y1}um ${x2}um ${y2}um; paint $t }
load inv -quiet
# wells
p -1.1 -1.3 1.38 1.35 pwell
p -1.15 1.95 1.43 5.75 nwell
# NMOS: W 1.0, L 0.28
p -0.7 0 0.98 1.0 ndiff
p 0 -0.3 0.28 4.9 poly
p -0.6 0.1 -0.24 0.9 ndc
p 0.52 0.1 0.88 0.9 ndc
# PMOS: W 2.0
p -0.7 2.6 0.98 4.6 pdiff
p 0 -0.3 0.28 4.9 poly
p -0.6 2.7 -0.24 4.5 pdc
p 0.52 2.7 0.88 4.5 pdc
# output metal joins the two drains
p 0.52 0.04 0.88 4.56 metal1
# input contact on the left
p -0.6 1.48 0.28 2.02 poly
p -0.5 1.57 -0.14 1.93 polyc
p -0.5 1.45 -0.14 2.05 metal1
# taps and rails
p -0.6 -1.06 0.88 -0.54 psd
p -0.5 -0.98 0.78 -0.62 psc
p -0.6 5.04 0.88 5.56 nsd
p -0.5 5.12 0.78 5.48 nsc
p -1.1 -1.1 1.38 -0.5 metal1
p -1.1 5.0 1.38 5.6 metal1
p -0.6 -0.6 -0.24 0.96 metal1
p -0.6 2.64 -0.24 5.1 metal1
# names
foreach {x y n} {-0.32 1.75 A 0.7 1.75 Y 0.1 -0.8 VSS 0.1 5.3 VDD} { box values ${x}um ${y}um ${x}um ${y}um; label $n c metal1; port make }
save inv
select top cell; drc catchup; drc check; drc catchup
puts "DRC count: [drc list count total]"
foreach {w b} [drc listall why] { puts "$w : [lrange $b 0 1]" }
box
# 1. with capacitance, for simulation
extract do local
extract all
ext2spice lvs; ext2spice cthresh 0; ext2spice -o inv.spice
# 2. transistors only, for LVS
ext2spice cthresh infinite; ext2spice -o inv_lvs.spice
gds write inv.gds
quit -noprompt
