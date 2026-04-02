#Written By: Eduardo Calvo Morales
import numpy as np
import matplotlib.pyplot as plt


MTOW = 41640
OEW = 23188
OEW_mod = 22349
max_payload = 11966
max_payload_mod = 11966
fuel_max = 6714
fuel_max_mod = 4000

cg_OEW = 0.31
cg_OEW_mod = 0.09

cg_front_cargo = -1.5
cg_aft_cargo = 0.9
cg_fuel = 0.30

cg_pass_front = -1.5
cg_pass_mid = 0.30
cg_pass_rear = 1.00
cg_pass_rear_mod = 0.9

n_pax = 100
mass_per_pax = 95
total_pax = n_pax * mass_per_pax

n_pax_mod = 88
mass_per_pax = 95
total_pax_mod = n_pax_mod * mass_per_pax

pax_front = 0.3 * total_pax
pax_mid = 0.4 * total_pax
pax_rear = 0.3 * total_pax

pax_front_mod = 0.35 * total_pax_mod
pax_mid_mod = 0.45 * total_pax_mod
pax_rear_mod = 0.20 * total_pax_mod

cargo_total = max_payload - total_pax
cargo_front = (5260/(5260+14410)) * cargo_total
cargo_aft = (14410/(5260+14410)) * cargo_total

def compute_cg(weights, positions):
    W = sum(weights)
    M = sum(w * x for w, x in zip(weights, positions))
    return M / W, W


weights = [OEW]
positions = [cg_OEW]
weights_mod = [OEW_mod]
positions_mod = [cg_OEW_mod]

paths = []
paths_mod = []

def add_segment(name, mass, pos, color):
    global weights, positions
    cg_list = []
    W_list = []

    cg, W = compute_cg(weights, positions)
    cg_list.append(cg)
    W_list.append(W)

    weights.append(mass)
    positions.append(pos)

    cg, W = compute_cg(weights, positions)
    cg_list.append(cg)
    W_list.append(W)

    paths.append((name, cg_list, W_list, color))

def add_segment_mod(name, mass, pos, color):
    global weights_mod, positions_mod
    cg_list = []
    W_list = []

    cg, W = compute_cg(weights_mod, positions_mod)
    cg_list.append(cg)
    W_list.append(W)

    weights_mod.append(mass)
    positions_mod.append(pos)

    cg, W = compute_cg(weights_mod, positions_mod)
    cg_list.append(cg)
    W_list.append(W)

    paths_mod.append((name, cg_list, W_list, color))

add_segment("Front passengers", pax_front, cg_pass_front, 'tab:blue')
add_segment("Mid passengers", pax_mid, cg_pass_mid, 'tab:cyan')
add_segment("Rear passengers", pax_rear, cg_pass_rear, 'tab:purple')

add_segment_mod("Front passengers (mod)", pax_front_mod, cg_pass_front, 'tab:blue')
add_segment_mod("Mid passengers (mod)", pax_mid_mod, cg_pass_mid, 'tab:cyan')
add_segment_mod("Rear passengers (mod)", pax_rear_mod, cg_pass_rear_mod, 'tab:purple')

add_segment("Front cargo", cargo_front, cg_front_cargo, 'tab:green')
add_segment("Aft cargo", cargo_aft, cg_aft_cargo, 'tab:olive')
add_segment_mod("Front cargo (mod)", cargo_front, cg_front_cargo, 'tab:green')
add_segment_mod("Aft cargo (mod)", cargo_aft, cg_aft_cargo, 'tab:olive')

cg_fuel_list = []
W_fuel_list = []

cg_fuel_list_mod = []
W_fuel_list_mod = []

for f in np.linspace(0, fuel_max, 20):
    w_temp = weights + [f]
    x_temp = positions + [cg_fuel]
    cg, W = compute_cg(w_temp, x_temp)
    cg_fuel_list.append(cg)
    W_fuel_list.append(W)

for f in np.linspace(0, fuel_max_mod, 20):
    w_temp = weights_mod + [f]
    x_temp = positions_mod + [cg_fuel]
    cg, W = compute_cg(w_temp, x_temp)
    cg_fuel_list_mod.append(cg)
    W_fuel_list_mod.append(W)

def loading_sequence(order):
    weights = [OEW]
    positions = [cg_OEW]

    cg_list = []
    W_list = []

    cg, W = compute_cg(weights, positions)
    cg_list.append(cg)
    W_list.append(W)

    for item in order:
        weights.append(item[0])
        positions.append(item[1])
        cg, W = compute_cg(weights, positions)
        cg_list.append(cg)
        W_list.append(W)

    for f in np.linspace(0, fuel_max, 15):
        w_temp = weights + [f]
        x_temp = positions + [cg_fuel]
        cg, W = compute_cg(w_temp, x_temp)
        cg_list.append(cg)
        W_list.append(W)

    return np.array(cg_list), np.array(W_list)

def loading_sequence_mod(order):
    weights = [OEW_mod]
    positions = [cg_OEW_mod]

    cg_list = []
    W_list = []

    cg, W = compute_cg(weights, positions)
    cg_list.append(cg)
    W_list.append(W)

    for item in order:
        weights.append(item[0])
        positions.append(item[1])
        cg, W = compute_cg(weights, positions)
        cg_list.append(cg)
        W_list.append(W)

    for f in np.linspace(0, fuel_max_mod, 15):
        w_temp = weights + [f]
        x_temp = positions + [cg_fuel]
        cg, W = compute_cg(w_temp, x_temp)
        cg_list.append(cg)
        W_list.append(W)

    return np.array(cg_list), np.array(W_list)

forward_order = [
    (cargo_front, cg_front_cargo),
    (pax_front, cg_pass_front),
    (pax_mid, cg_pass_mid),
    (pax_rear, cg_pass_rear),
    (cargo_aft, cg_aft_cargo),
]

aft_order = [
    (cargo_aft, cg_aft_cargo),
    (pax_rear, cg_pass_rear),
    (pax_mid, cg_pass_mid),
    (pax_front, cg_pass_front),
    (cargo_front, cg_front_cargo),
]

forward_order_mod = [
    (cargo_front, cg_front_cargo),
    (pax_front_mod, cg_pass_front),
    (pax_mid_mod, cg_pass_mid),
    (pax_rear_mod, cg_pass_rear_mod),
    (cargo_aft, cg_aft_cargo),
]

aft_order_mod = [
    (cargo_aft, cg_aft_cargo),
    (pax_rear_mod, cg_pass_rear_mod),
    (pax_mid_mod, cg_pass_mid),
    (pax_front_mod, cg_pass_front),
    (cargo_front, cg_front_cargo),
]

cg_fwd, W_fwd = loading_sequence(forward_order)
cg_aft, W_aft = loading_sequence(aft_order)

cg_fwd_mod, W_fwd_mod = loading_sequence_mod(forward_order_mod)
cg_aft_mod, W_aft_mod = loading_sequence_mod(aft_order_mod)

W_common = np.linspace(OEW, MTOW, 300)
cg_fwd_i = np.interp(W_common, W_fwd, cg_fwd)
cg_aft_i = np.interp(W_common, W_aft, cg_aft)

W_common_mod = np.linspace(OEW_mod, MTOW, 300)
cg_fwd_i_mod = np.interp(W_common_mod, W_fwd_mod, cg_fwd_mod)
cg_aft_i_mod = np.interp(W_common_mod, W_aft_mod, cg_aft_mod)   

margin = 0.02
cg_fwd_i -= margin
cg_aft_i += margin
cg_fwd_i_mod -= margin
cg_aft_i_mod += margin

plt.figure(figsize=(10,7))

plt.fill_betweenx(
    W_common,
    cg_fwd_i * 100,
    cg_aft_i * 100,
    color='lightgray',
    alpha=0.5,
    label='CG envelope ($\pm$ 2%)')

plt.fill_betweenx(
    W_common_mod,
    cg_fwd_i_mod * 100,
    cg_aft_i_mod * 100,
    color='lightblue',
    alpha=0.5,
    label='CG envelope modified ($\pm$ 2%)'
)

plt.plot(cg_fwd_i * 100, W_common, '--', color='black', linewidth=1)
plt.plot(cg_aft_i * 100, W_common, '--', color='black', linewidth=1)
plt.plot(cg_fwd_i_mod * 100, W_common_mod, '--', color='black', linewidth=1)
plt.plot(cg_aft_i_mod * 100, W_common_mod, '--', color='black', linewidth=1)

for name, cg_seg, W_seg, color in paths:
    plt.plot([c*100 for c in cg_seg], W_seg,
             '-', linewidth=2, color=color, label=name)
    
for name, cg_seg, W_seg, color in paths_mod:
    plt.plot([c*100 for c in cg_seg], W_seg,
             '-', linewidth=2, color=color)


plt.plot([c*100 for c in cg_fuel_list], W_fuel_list,
         '-', linewidth=2.5, color='red', label='Fuel')

plt.plot([c*100 for c in cg_fuel_list_mod], W_fuel_list_mod,
         '-', linewidth=2.5, color='blue', label='Fuel(mod)')

plt.scatter(cg_OEW * 100, OEW, color='black', zorder=5)
plt.text(cg_OEW * 100, OEW + 300, 'OEW')
plt.scatter(cg_OEW_mod * 100, OEW_mod, color='black', zorder=5)
plt.text(cg_OEW_mod * 100, OEW_mod + 300, 'OEW (mod)')

plt.xlabel('CG position (% MAC)')
plt.ylabel('Weight (kg)')
plt.title('CRJ1000 and CRJXXX Loading Diagram comparison')
plt.grid()
plt.legend(loc='best')

plt.tight_layout()
plt.show()