#Written By: Tin Talan
import numpy as np
import matplotlib.pyplot as plt

# -----------------------------
# Input data
# -----------------------------
x_cg = np.array([0.00, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45, 0.50,
                 0.60, 0.70, 0.80, 0.90, 1.00])

ShS_cruise = np.array([
    -0.151440531, -0.08080277253, -0.04549713226, -0.01019149199,
     0.02511414827, 0.06041978854, 0.09572542881, 0.1310310691,
     0.1663367093, 0.2016423496, 0.2722536301, 0.3428649107,
     0.4134761912, 0.4840874717, 0.5546987523
])

ShS_cruise_neutral = np.array([
    -0.1867196933,
    -0.1161084128,
    -0.08080277253,
    -0.04549713226,
    -0.01019149199,
     0.02511414827,
     0.06041978854,
     0.09572542881,
     0.1310310691,
     0.1663367093,
     0.2369479899,
     0.3075592704,
     0.3781705509,
     0.4487818315,
     0.519393112
])


ShS_app = np.array([
    -0.07051395341, -0.01130773697, 0.01829537125, 0.04789847947,
     0.07750158769, 0.1071046959, 0.1367078041, 0.1663109123,
     0.1959140206, 0.2255171288, 0.2847233452, 0.3439295617,
     0.4031357781, 0.4623419945, 0.5215482110
])


ShS_app_control = np.array([
     0.1867124869,  0.1414897395,  0.1188783658,  0.0962669921,
     0.0736556184,  0.0510442447,  0.0284328710,  0.0058214973,
    -0.0167898764, -0.0394012501, -0.0846239975, -0.1298467449,
    -0.1750694923, -0.2202922397, -0.2655149871
])


#-------------modified-------------

Shs_cruise_neutral_mod = np.array([
    -0.168924345,
    -0.0968638098,
    -0.06179949746,
    -0.02673518511,
    0.00832912723,
    0.04339343958,
    0.07845775193,
    0.1135220643,
    0.1485863766,
    0.183650689,
    0.2537793137,
    0.3239079384,
    0.394036563,
    0.4641651877,
    0.5342938124
])

Shs_cruise_mod = np.array([
    -0.1319281221,
    -0.06179949746,
    -0.02673518511,
    0.00832912723,
    0.04339343958,
    0.07845775193,
    0.1135220643,
    0.1485863766,
    0.183650689,
    0.2187150013,
    0.288843026,
    0.3589722507,
    0.4291008754,
    0.4992295001,
    0.5693581248
])

Shs_control_mod = np.array([
    0.1807562223,
    0.1264889254,
    0.09935527695,
    0.07222162852,
    0.04508798008,
    0.01795433164,
    -0.00917931673,
    -0.0363129651,
    -0.06344661357,
    -0.09058026211,
    -0.144847559,
    -0.1991148559,
    -0.2533821527,
    -0.3076494494,
    -0.3619167465
])


# -----------------------------
# Filter only positive values
# -----------------------------
mask_cr = ShS_cruise >= 0
mask_ap = ShS_app >= 0
mask_ctrl = ShS_app_control >= 0
mask_cr_neutral = ShS_cruise_neutral >= 0
mask_cr_mod = Shs_cruise_mod >= 0
mask_ctrl_mod = Shs_control_mod >= -20.
mask_cr_neutral_mod = Shs_cruise_neutral_mod >= 0

x_cr = x_cg[mask_cr]
y_cr = ShS_cruise[mask_cr]

x_ap = x_cg[mask_ap]
y_ap = ShS_app[mask_ap]

x_ctrl = x_cg[mask_ctrl]
y_ctrl = ShS_app_control[mask_ctrl]

x_cr_neutral = x_cg[mask_cr_neutral]
y_cr_neutral = ShS_cruise_neutral[mask_cr_neutral]

x_cr_mod = x_cg[mask_cr_mod]
y_cr_mod = Shs_cruise_mod[mask_cr_mod]

x_ctrl_mod = x_cg[mask_ctrl_mod]
y_ctrl_mod = Shs_control_mod[mask_ctrl_mod]

x_cr_neutral_mod = x_cg[mask_cr_neutral_mod]
y_cr_neutral_mod = Shs_cruise_neutral_mod[mask_cr_neutral_mod]

# -----------------------------
# Linear fits
# -----------------------------
a_cr, b_cr = np.polyfit(x_cr, y_cr, 1)
a_ap, b_ap = np.polyfit(x_ap, y_ap, 1)
a_ctrl, b_ctrl = np.polyfit(x_ctrl, y_ctrl, 1)
a_cr_neutral, b_cr_neutral = np.polyfit(x_cr_neutral, y_cr_neutral, 1)
a_cr_mod, b_cr_mod = np.polyfit(x_cr_mod, y_cr_mod, 1)
a_cr_neutral_mod, b_cr_neutral_mod = np.polyfit(x_cr_neutral_mod, y_cr_neutral_mod, 1)
a_ctrl_mod, b_ctrl_mod = np.polyfit(x_ctrl_mod, y_ctrl_mod, 1)
# Smooth lines
x_plot = np.linspace(-0.14, 1, 300)
y_cr_fit = a_cr * x_plot + b_cr
y_ap_fit = a_ap * x_plot + b_ap
y_ctrl_fit = a_ctrl * x_plot + b_ctrl
y_cr_neutral_fit = a_cr_neutral * x_plot + b_cr_neutral
y_cr_mod_fit = a_cr_mod * x_plot + b_cr_mod
y_ctrl_mod_fit = a_ctrl_mod * x_plot + b_ctrl_mod
y_cr_neutral_mod_fit = a_cr_neutral_mod * x_plot + b_cr_neutral_mod

# -----------------------------
# Plot
# -----------------------------
fig, ax = plt.subplots(figsize=(9, 6))

# Plot only positive data points
# ax.plot(x_cr, y_cr, 'o', label='Cruise')
# ax.plot(x_ap, y_ap, 's', label='Approach')
# ax.plot(x_ctrl, y_ctrl, '^', label='Controllability')

# Plot fitted lines
ax.plot(x_plot, y_cr_fit, '-',color = 'dimgray', label='Stability', alpha = 0.4)
ax.plot(x_plot, y_cr_neutral_fit, '--', color = 'dimgray', label='Stability(Neutral)', alpha = 0.4)
# ax.plot(x_plot, y_ap_fit, '--', label='Stability(Approach)')
ax.plot(x_plot, y_ctrl_fit, '-', color = 'gray', label='Controllability', alpha = 0.8)
ax.plot(x_plot, y_cr_mod_fit, '-', color = 'blue', label='Stability (Modified)')
ax.plot(x_plot, y_cr_neutral_mod_fit, '--', color = 'blue', label='Stability (Neutral Modified)')
ax.plot(x_plot, y_ctrl_mod_fit, '-', color = 'orange', label='Controllability(Modified) ')


ax.set_xlabel(r'$\bar{x}_{cg}$', fontsize=16)
ax.set_ylabel(r'$S_h/S$', fontsize=16)
ax.grid(True)

# Limit axes to positive region
ax.set_xlim(-0.14, 0.6)
ax.set_ylim(bottom=0, top=0.4)

# Legend
ax.legend(loc='upper left', fontsize=12)

# Equation box
# eq_text = (
#     rf'Stability: $S_h/S = {a_cr:.4f}\,\bar{{x}}_{{cg}} {b_cr:+.4f}$' + '\n'
#     # + rf'Approach: $S_h/S = {a_ap:.4f}\,\bar{{x}}_{{cg}} {b_ap:+.4f}$' + '\n'
#     + rf'Stability(Neutral): $S_h/S = {a_cr_neutral:.4f}\,\bar{{x}}_{{cg}} {b_cr_neutral:+.4f}$' + '\n'
#     rf'$S_h/S = {a_ctrl:.4f}\,\bar{{x}}_{{cg}} {b_ctrl:+.4f}$'
# )

# ax.text(
#     0.5, 0.7, eq_text,
#     transform=ax.transAxes,
#     fontsize=16,
#     bbox=dict(boxstyle='round', facecolor='white', alpha=0.9)
# )

plt.tight_layout()
plt.show()