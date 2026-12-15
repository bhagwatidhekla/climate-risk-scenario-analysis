"""Climate risk scenario analysis for Atul Ltd (public data).

Physical risk: expected annual loss (EAL) per site and hazard from ThinkHazard levels, scaled by
IPCC AR6 multipliers for the warming in each scenario. Transition risk: carbon cost on Scope 1
and Scope 2 under NGFS Phase V style carbon prices, for business as usual (BAU) and the SBTi plan.
All money is INR crore. Run `python climate_risk.py` to rebuild outputs/*.csv and print the checks.
"""
import os
import pandas as pd

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE_YEAR = 2025
YEARS = (2030, 2040, 2050)
SCEN = ('Net Zero 2050', 'Delayed Transition', 'Current Policies')
HAZARDS = ('coastal', 'flood', 'cyclone', 'water', 'heat')
POINTS = (1.0, 1.5, 2.0, 4.0)


def load():
    d = {k: pd.read_csv(f'{ROOT}/data/{k}.csv') for k in ('sites', 'inputs', 'assumptions', 'ipcc_multipliers', 'scenarios', 'emissions_paths')}
    d['I'] = dict(zip(d['inputs'].item, d['inputs'].value.astype(float)))
    d['A'] = dict(zip(d['assumptions'].item, d['assumptions'].value.astype(float)))
    return d


D = load()


def derived(I=None):
    I = I or D['I']
    ebitda = I['pbt'] + I['finance_cost'] + I['dep_amort'] - I['other_income']
    margin = (I['revenue'] - I['materials'] - I['power_fuel_water']) / I['revenue']
    inr_per_usd2010 = I['inr_per_usd'] * I['usd_cpi_2010_to_2024']
    return dict(ebitda=ebitda, margin=margin, inr_per_usd2010=inr_per_usd2010,
                daily_contribution=I['revenue'] * margin / 365)


def curve(hazard, t):
    """Piecewise linear multiplier versus pre-industrial at warming t, through 1.0, 1.5, 2.0 and 4.0°C."""
    r = D['ipcc_multipliers'].set_index('hazard').loc[hazard]
    m = (r.m_1_0, r.m_1_5, r.m_2_0, r.m_4_0)
    if t <= 1.5:
        return m[0] + (m[1] - m[0]) * (t - 1.0) / 0.5
    if t <= 2.0:
        return m[1] + (m[2] - m[1]) * (t - 1.5) / 0.5
    return m[2] + (m[3] - m[2]) * (t - 2.0) / 2.0


def ratio(hazard, t):
    """How much more frequent (or severe) the hazard is at warming t than today."""
    return curve(hazard, t) / curve(hazard, D['I']['warming_today'])


def prob(level, A):
    return {'High': A['p_high'], 'Medium': A['p_medium'], 'Low': A['p_low'], 'Very low': A['p_very_low']}[level]


def physical(warming, year=BASE_YEAR, o=None):
    """Site-by-hazard expected annual loss (INR crore) at a warming level, in a given year's money."""
    A = dict(D['A'], **(o or {})); I = D['I']; x = derived()
    dc = x['daily_contribution'] * A.get('margin_scale', 1)
    g = (1 + A['growth']) ** (year - BASE_YEAR)
    rows = []
    for s in D['sites'].itertuples():
        day = dc * s.rev_share
        ppe = I['ppe_net'] * s.ppe_share
        spec = {
            'coastal': (s.coastal_level, s.coastal_exposure, A['coastal_downtime'] * day + A['coastal_damage'] * ppe),
            'flood': (s.flood_level, s.flood_exposure, A['flood_downtime'] * day + A['flood_damage'] * ppe),
            'cyclone': (s.cyclone_level, 1.0, A['cyclone_downtime'] * day + A['cyclone_damage'] * ppe),
            'water': (s.water_level, s.water_exposure, A['water_curtail_days'] * A['water_curtail_share'] * day),
        }
        for h, (lvl, ex, impact) in spec.items():
            impact *= A.get('impact_scale', 1)
            p = prob(lvl, A)
            m = ratio(h, warming)
            rows.append(dict(site=s.id, hazard=h, level=lvl, p=p, exposure=ex, impact=impact, multiplier=m,
                             eal=p * ex * impact * m * g))
        # chronic heat: extra working hours lost compared with today, on the site's share of employee cost
        m = ratio('heat', warming)
        heat = I['employee_cost'] * s.rev_share * A['heat_industry_factor'] * A['heat_base_loss'] * (m - 1)
        rows.append(dict(site=s.id, hazard='heat', level=s.heat_level, p=1.0, exposure=A['heat_industry_factor'],
                         impact=I['employee_cost'] * s.rev_share * A['heat_base_loss'], multiplier=m, eal=heat * g))
    return pd.DataFrame(rows)


def transition(scenario, year, case, o=None):
    """Carbon cost (INR crore) on Scope 1 and Scope 2 in one scenario, year and emissions case."""
    A = dict(D['A'], **(o or {})); x = derived()
    sc = D['scenarios'].set_index(['scenario', 'year']).loc[(scenario, year)]
    ep = D['emissions_paths'].set_index(['year', 'case'])
    e = ep.loc[(year, case)]
    if case == 'Plan' and A.get('plan_delivery', 1) != 1:  # only part of the planned cut is delivered
        b, k = ep.loc[(year, 'BAU')], A['plan_delivery']
        e = pd.Series(dict(scope1=b.scope1 - k * (b.scope1 - e.scope1), scope2=b.scope2 - k * (b.scope2 - e.scope2)))
    price = sc.price_usd2010 * x['inr_per_usd2010'] * A.get('price_scale', 1)
    free = A.get(f'free_{year}', sc.free_alloc)
    keep = 1 - A['customer_passthrough']
    s1 = e.scope1 * price * (1 - free) * sc.covered * keep / 1e7
    s2 = e.scope2 * price * A['scope2_passthrough'] * sc.covered * keep / 1e7
    return dict(scenario=scenario, year=year, case=case, warming=sc.warming_c, price_inr=price, covered=int(sc.covered),
                free_alloc=free, scope1_t=e.scope1, scope2_t=e.scope2, cost_s1=s1, cost_s2=s2, transition=s1 + s2)


def summary(o=None):
    A = dict(D['A'], **(o or {})); x = derived()
    rows = []
    for sc in SCEN:
        for y in YEARS:
            w = D['scenarios'].set_index(['scenario', 'year']).loc[(sc, y)].warming_c
            ph = physical(w, y, o).eal.sum()
            eb = x['ebitda'] * (1 + A['growth']) ** (y - BASE_YEAR)
            for case in ('BAU', 'Plan'):
                t = transition(sc, y, case, o)
                rows.append(dict(t, physical=ph, total=ph + t['transition'], ebitda=eb,
                                 total_pct=(ph + t['transition']) / eb))
    return pd.DataFrame(rows)


def severe_event(o=None):
    """One severe cyclone with storm surge at the Atul site (INR crore, FY2025-26 money)."""
    A = dict(D['A'], **(o or {})); I = D['I']; x = derived()
    s = D['sites'].set_index('id').loc['ATL']
    loss = A['severe_downtime'] * x['daily_contribution'] * s.rev_share + A['severe_damage'] * I['ppe_net'] * s.ppe_share
    return dict(loss=loss, pct_ebitda=loss / x['ebitda'])


SENS = [  # (label, overrides low, overrides high)
    ('Carbon price -50% / +50%', {'price_scale': 0.5}, {'price_scale': 1.5}),
    ('Free allocation in 2040: 60% / 20%', {'free_2040': 0.6}, {'free_2040': 0.2}),
    ('SBTi plan delivers 100% / 75% of its cuts', {'plan_delivery': 1.0}, {'plan_delivery': 0.75}),
    ('Customer pass-through: 50% / 0%', {'customer_passthrough': 0.5}, {'customer_passthrough': 0.0}),
    ('Growth: 6% / 2% a year', {'growth': 0.06}, {'growth': 0.02}),
    ('Physical impacts: half / double', {'impact_scale': 0.5}, {'impact_scale': 2.0}),
]


def sensitivity(scenario='Net Zero 2050', year=2040, case='Plan'):
    def val(o):
        s = summary(o)
        return float(s[(s.scenario == scenario) & (s.year == year) & (s.case == case)].total_pct.iloc[0])
    base = val({})
    rows = [dict(driver=l, low=val(lo), high=val(hi), base=base) for l, lo, hi in SENS]
    return pd.DataFrame(rows)


def checks():
    x = derived(); s = summary(); today = physical(D['I']['warming_today'])
    c = {
        'EBITDA rebuilds from the income statement': abs(x['ebitda'] - 780.61) < 0.01,
        'Site revenue shares add to 100%': abs(D['sites'].rev_share.sum() - 1) < 1e-9,
        'Site PPE shares add to 100%': abs(D['sites'].ppe_share.sum() - 1) < 1e-9,
        'Multipliers equal 1 at today\'s warming': all(abs(ratio(h, D['I']['warming_today']) - 1) < 1e-12 for h in HAZARDS),
        'Chronic heat loss is zero today': abs(today.query("hazard == 'heat'").eal.sum()) < 1e-12,
        'Current Policies has no direct carbon cost (Atul not under CCTS)': s.query("scenario == 'Current Policies'").transition.abs().sum() == 0,
        'SBTi plan cost is never above BAU': all(s.query("case == 'Plan'").transition.values <= s.query("case == 'BAU'").transition.values + 1e-9),
        'Physical loss is highest in Current Policies 2050': s.query('year == 2050').groupby('scenario').physical.first().idxmax() == 'Current Policies',
    }
    return c


def build():
    out = f'{ROOT}/outputs'
    os.makedirs(out, exist_ok=True)
    s = summary(); s.to_csv(f'{out}/scenario_summary.csv', index=False)
    physical(D['I']['warming_today']).to_csv(f'{out}/physical_today.csv', index=False)
    physical(2.0, 2050).to_csv(f'{out}/physical_cp2050.csv', index=False)
    sensitivity().to_csv(f'{out}/sensitivity_nz2040_plan.csv', index=False)
    return s


if __name__ == '__main__':
    s = build(); x = derived()
    pd.set_option('display.width', 200)
    print({k: round(v, 4) for k, v in x.items()})
    print(s[['scenario', 'year', 'case', 'price_inr', 'physical', 'transition', 'total', 'ebitda', 'total_pct']].round(2))
    t = physical(D['I']['warming_today'])
    print('today EAL', round(t.eal.sum(), 2), t.groupby('hazard').eal.sum().round(2).to_dict())
    print(t.groupby('site').eal.sum().round(2).to_dict())
    print('severe', severe_event())
    print(sensitivity().round(4))
    c = checks(); print(f"{sum(c.values())} of {len(c)} checks pass", [k for k, v in c.items() if not v])
