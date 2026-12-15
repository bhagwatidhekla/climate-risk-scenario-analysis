"""Charts for the climate risk scenario analysis. Run: python charts.py"""
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import climate_risk as cr

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'outputs')
GREEN, GOLD, BLUE, RUST, GREY = '#1f6f4a', '#e0a21b', '#5b8fb9', '#b5523b', '#8c8c8c'
plt.rcParams.update({
    'font.family': 'DejaVu Sans', 'font.size': 11, 'axes.titlesize': 13, 'axes.titleweight': 'bold',
    'axes.spines.top': False, 'axes.spines.right': False, 'axes.edgecolor': GREY, 'axes.grid': True,
    'grid.color': '#e6e6e6', 'axes.axisbelow': True, 'figure.dpi': 160, 'savefig.bbox': 'tight',
    'legend.frameon': False,
})
SITE = {'ATL': 'Atul (Valsad)', 'ANK': 'Ankleshwar', 'PAN': 'Panoli', 'TAR': 'Tarapur', 'AMB': 'Ambernath'}
HZ = {'coastal': 'Coastal flood', 'flood': 'River or urban flood', 'cyclone': 'Cyclone', 'water': 'Water scarcity', 'heat': 'Extreme heat (chronic)'}
LEVEL = {'Very low': 0, 'Low': 1, 'Medium': 2, 'High': 3}
SC_COL = {'Net Zero 2050': GREEN, 'Delayed Transition': GOLD, 'Current Policies': RUST}


def save(fig, name):
    fig.savefig(os.path.join(OUT, name)); plt.close(fig)


def fig1_hazard_map():
    s = cr.D['sites'].set_index('id')
    cols = ['coastal_level', 'flood_level', 'cyclone_level', 'water_level', 'heat_level', 'landslide_level', 'wildfire_level']
    names = ['Coastal\nflood', 'River or\nurban flood', 'Cyclone', 'Water\nscarcity', 'Extreme\nheat', 'Landslide', 'Wildfire']
    m = np.array([[LEVEL[s.loc[i, c]] for c in cols] for i in s.index])
    from matplotlib.colors import ListedColormap
    cmap = ListedColormap(['#eef3ee', '#cfe3d3', GOLD, RUST])
    fig, ax = plt.subplots(figsize=(9.5, 4.2))
    ax.imshow(m, cmap=cmap, vmin=0, vmax=3, aspect='auto')
    inv = {v: k for k, v in LEVEL.items()}
    for i in range(m.shape[0]):
        for j in range(m.shape[1]):
            ax.text(j, i, inv[m[i, j]], ha='center', va='center', fontsize=9, color='white' if m[i, j] == 3 else '#222')
    ax.set_xticks(range(len(cols)), names, fontsize=9); ax.set_yticks(range(len(s)), [SITE[i] for i in s.index])
    ax.grid(False); ax.tick_params(length=0)
    for sp in ax.spines.values(): sp.set_visible(False)
    ax.set_title('ThinkHazard levels at the five plant districts')
    save(fig, 'fig1_hazard_levels.png')


def fig2_eal_today():
    t = cr.physical(cr.D['I']['warming_today'])
    p = t[t.hazard != 'heat'].pivot_table(index='site', columns='hazard', values='eal', aggfunc='sum').reindex(list(SITE))
    fig, ax = plt.subplots(figsize=(9, 4.6))
    left = np.zeros(len(p)); colors = {'coastal': BLUE, 'flood': '#9ec3dd', 'cyclone': GREEN, 'water': GOLD}
    for h in ('coastal', 'cyclone', 'flood', 'water'):
        ax.barh([SITE[i] for i in p.index], p[h], left=left, color=colors[h], label=HZ[h]); left += p[h].values
    for i, v in enumerate(left):
        ax.text(v + 0.05, i, f'Rs {v:.2f} cr', va='center', fontsize=9)
    ax.invert_yaxis(); ax.set_xlabel('Expected annual loss today, INR crore'); ax.set_xlim(0, left.max() * 1.25)
    ax.set_title(f'Physical risk today: Rs {left.sum():.2f} crore a year across five sites')
    ax.legend(loc='lower right', fontsize=9)
    save(fig, 'fig2_eal_today.png')


def fig3_physical_scenarios():
    s = cr.summary().query("case == 'BAU'")
    fig, ax = plt.subplots(figsize=(9, 4.8))
    x = np.arange(len(cr.YEARS)); w = 0.26
    for k, sc in enumerate(cr.SCEN):
        v = s[s.scenario == sc].physical.values
        ax.bar(x + (k - 1) * w, v, w, color=SC_COL[sc], label=sc)
        for i, val in enumerate(v):
            ax.text(x[i] + (k - 1) * w, val + 0.6, f'{val:.1f}', ha='center', fontsize=8)
    ax.axhline(cr.physical(cr.D['I']['warming_today']).eal.sum(), color=GREY, ls='--', lw=1)
    ax.text(-0.45, cr.physical(cr.D['I']['warming_today']).eal.sum() + 0.8, 'Today', color=GREY, fontsize=9)
    ax.set_xticks(x, [str(y) for y in cr.YEARS]); ax.set_ylabel('Expected annual loss, INR crore')
    ax.set_title('Physical risk grows most where warming is highest')
    ax.legend(fontsize=9, loc='upper left')
    save(fig, 'fig3_physical_scenarios.png')


def fig4_transition():
    s = cr.summary()
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.6), sharey=True)
    for ax, case in zip(axes, ('BAU', 'Plan')):
        x = np.arange(len(cr.YEARS)); w = 0.26
        for k, sc in enumerate(cr.SCEN):
            v = s[(s.scenario == sc) & (s.case == case)].total_pct.values * 100
            ax.bar(x + (k - 1) * w, v, w, color=SC_COL[sc], label=sc)
            for i, val in enumerate(v):
                ax.text(x[i] + (k - 1) * w, val + 4, f'{val:.0f}%', ha='center', fontsize=8)
        ax.set_xticks(x, [str(y) for y in cr.YEARS])
        ax.set_title('Business as usual' if case == 'BAU' else 'SBTi plan delivered')
    axes[0].set_ylabel('Physical plus carbon cost, % of EBITDA'); axes[0].legend(fontsize=9, loc='upper left')
    fig.suptitle('Total climate cost as a share of EBITDA', fontweight='bold')
    save(fig, 'fig4_total_cost_pct.png')


def fig5_sensitivity():
    t = cr.sensitivity().iloc[::-1]
    base = t.base.iloc[0] * 100
    fig, ax = plt.subplots(figsize=(9, 4.4))
    for i, r in enumerate(t.itertuples()):
        lo, hi = r.low * 100, r.high * 100
        ax.barh(i, hi - base, left=base, color=RUST); ax.barh(i, lo - base, left=base, color=GREEN)
        ax.text(min(lo, hi) - 0.6, i, f'{min(lo, hi):.1f}%', va='center', ha='right', fontsize=8)
        ax.text(max(lo, hi) + 0.6, i, f'{max(lo, hi):.1f}%', va='center', fontsize=8)
    ax.axvline(base, color='#222', lw=1)
    ax.set_yticks(range(len(t)), t.driver, fontsize=9); ax.set_xlim(0, 48)
    ax.set_xlabel('Total climate cost, % of EBITDA (Net Zero 2050, 2040, SBTi plan)')
    ax.set_title(f'What moves the 2040 answer (base {base:.1f}%)')
    save(fig, 'fig5_sensitivity.png')


def fig6_plan_value():
    s = cr.summary().query("scenario == 'Net Zero 2050'")
    b = s[s.case == 'BAU'].transition.values; p = s[s.case == 'Plan'].transition.values
    x = np.arange(len(cr.YEARS)); w = 0.36
    fig, ax = plt.subplots(figsize=(9, 4.8))
    ax.bar(x - w / 2, b, w, color=GREY, label='Carbon cost, business as usual')
    ax.bar(x + w / 2, p, w, color=GREEN, label='Carbon cost, SBTi plan')
    for i in range(len(x)):
        ax.text(x[i] - w / 2, b[i] + 80, f'{b[i]:,.0f}', ha='center', fontsize=9)
        ax.text(x[i] + w / 2, p[i] + 80, f'{p[i]:,.0f}', ha='center', fontsize=9, color=GREEN)
    ax.set_xticks(x, [str(y) for y in cr.YEARS]); ax.set_ylabel('INR crore a year')
    ax.set_title('Net Zero 2050: the SBTi plan avoids most of the carbon cost')
    ax.legend(fontsize=9, loc='upper left')
    save(fig, 'fig6_plan_value.png')


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for f in (fig1_hazard_map, fig2_eal_today, fig3_physical_scenarios, fig4_transition, fig5_sensitivity, fig6_plan_value):
        f()
    print('charts ok')
