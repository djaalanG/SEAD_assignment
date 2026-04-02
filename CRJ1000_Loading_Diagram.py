#Written By: Eduardo Calvo Morales
import numpy as np
import matplotlib.pyplot as plt


MTOW = 41640
OEW = 23188
max_payload = 11966
fuel_max = 6714

cg_OEW = 0.31

cg_front_cargo = -1.5
cg_aft_cargo = 0.9
cg_fuel = 0.30

cg_pass_front = -1.5
cg_pass_mid = 0.30
cg_pass_rear = 1.00

n_pax = 100
mass_per_pax = 95
total_pax = n_pax * mass_per_pax

pax_front = 0.3 * total_pax
pax_mid = 0.4 * total_pax
pax_rear = 0.3 * total_pax

cargo_total = max_payload - total_pax
cargo_front = (5260/(5260+14410)) * cargo_total
cargo_aft = (14410/(5260+14410)) * cargo_total

def compute_cg(weights, positions):
    W = sum(weights)
    M = sum(w * x for w, x in zip(weights, positions))
    return M / W, W


weights = [OEW]
positions = [cg_OEW]

cg_current, W_current = compute_cg(weights, positions)

paths = []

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

add_segment("Front passengers", pax_front, cg_pass_front, 'tab:blue')
add_segment("Mid passengers", pax_mid, cg_pass_mid, 'tab:cyan')
add_segment("Rear passengers", pax_rear, cg_pass_rear, 'tab:purple')

add_segment("Front cargo", cargo_front, cg_front_cargo, 'tab:green')
add_segment("Aft cargo", cargo_aft, cg_aft_cargo, 'tab:olive')


cg_fuel_list = []
W_fuel_list = []

for f in np.linspace(0, fuel_max, 20):
    w_temp = weights + [f]
    x_temp = positions + [cg_fuel]
    cg, W = compute_cg(w_temp, x_temp)
    cg_fuel_list.append(cg)
    W_fuel_list.append(W)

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

cg_fwd, W_fwd = loading_sequence(forward_order)
cg_aft, W_aft = loading_sequence(aft_order)

W_common = np.linspace(OEW, MTOW, 300)
cg_fwd_i = np.interp(W_common, W_fwd, cg_fwd)
cg_aft_i = np.interp(W_common, W_aft, cg_aft)

margin = 0.02
cg_fwd_i -= margin
cg_aft_i += margin

plt.figure(figsize=(10,7))

plt.fill_betweenx(
    W_common,
    cg_fwd_i * 100,
    cg_aft_i * 100,
    color='lightgray',
    alpha=0.5,
    label='CG envelope ($\pm$2%)'
)

plt.plot(cg_fwd_i * 100, W_common, '--', color='black', linewidth=1)
plt.plot(cg_aft_i * 100, W_common, '--', color='black', linewidth=1)

for name, cg_seg, W_seg, color in paths:
    plt.plot([c*100 for c in cg_seg], W_seg,
             '-', linewidth=2, color=color, label=name)


plt.plot([c*100 for c in cg_fuel_list], W_fuel_list,
         '-', linewidth=2.5, color='red', label='Fuel')


plt.scatter(cg_OEW * 100, OEW, color='black', zorder=5)
plt.text(cg_OEW * 100, OEW + 300, 'OEW')

plt.xlabel('CG position (% MAC)')
plt.ylabel('Weight (kg)')
plt.title('CRJ1000 Loading Diagram (Potato Diagram with Contributions)')
plt.grid()
plt.legend(loc='best')

plt.tight_layout()
plt.show()