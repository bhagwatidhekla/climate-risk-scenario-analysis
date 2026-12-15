# Methodology: climate risk scenario analysis for Atul Ltd

## 1. Question

IFRS S2 asks a company to describe how resilient its strategy is under climate scenarios, for both physical and transition risk. What would that analysis show for Atul Ltd's five plants and its Scope 1 and 2 emissions, in money, from 2030 to 2050?

## 2. Standards and sources

- **IFRS S2 Climate-related Disclosures (ISSB, issued June 2023, effective 1 January 2024); amendments to greenhouse gas disclosures (December 2025, effective 1 January 2027)**: Physical and transition risk, scenario analysis and climate resilience (paragraphs 10 to 22).
- **TCFD Recommendations of the Task Force on Climate-related Financial Disclosures (June 2017)**: Risk types (acute, chronic, policy, market) and the 2°C or lower scenario.
- **NGFS Climate Scenarios, Phase V (November 2024), and scenario narratives note (November 2025)**: Three scenarios, carbon price ranges and warming outcomes. The November 2025 note covers Net Zero 2050, Current Policies and Fragmented World; Delayed Transition comes from Phase V.
- **IPCC AR6 Working Group I, Summary for Policymakers (August 2021)**: Warming today and by scenario; change in heat, rain and drought (Figure SPM.6).
- **ThinkHazard (GFDRR), district reports, read December 2026**: Hazard levels for the five plant districts.
- **ILO, Working on a Warmer Planet (1 July 2019)**: Working hours lost to heat stress in India.
- **Carbon Credit Trading Scheme, 2023 (S.O. 2825(E)) and GEI Target Rules, 2025 (G.S.R. 739(E), 8 October 2025), with the January 2026 notification of new sectors**: Atul's chlor-alkali plant at Valsad is an obligated entity (CNAOE001GJ): baseline 2.9820, targets 2.9134 (FY2025-26) and 2.7342 (FY2026-27) tCO2e per tonne of equivalent product.
- **Coromandel International, TCFD report FY2024-25**: Peer comparison: an Indian chemicals and fertiliser maker that publishes a scenario analysis.

## 3. Company baseline (FY2025-26, standalone, INR crore)

- Revenue 5,563.57; EBITDA = PBT 759.97 + finance cost 3.59 + depreciation 215.96 - other income 198.91 = **780.61**.
- Contribution margin = (revenue - materials - power, fuel and water) / revenue = **35.95%**. A day of full shutdown loses 5.48 crore.
- Net PPE 1,640.07. Scope 1 405,558 t and Scope 2 202,993 t (BRSR p140).

## 4. Physical risk

For each site and acute hazard: expected annual loss = probability x exposure x impact x ratio to today x growth.

- **Probability** from the ThinkHazard level: High 0.1, Medium 0.02, Low 0.001, Very low 0.0002 a year (A1 to A4).
- **Exposure** scales the district level to the site: coastal distance, drainage and water recycling (Sites sheet, assumptions).
- **Impact** = downtime days x daily contribution x site share + damage share x site PPE. Coastal flood 14 days and 2%; flood 7 days and 1%; cyclone 4 days and 0.5%; water scarcity 10% of output for 60 days.
- **Chronic heat** = employee cost x site share x 0.25 industry factor x 5% of hours lost today x (ratio - 1). Only the extra loss against today counts.
- **Ratio to today** = multiplier at scenario warming / multiplier at 1.1°C, linear between the IPCC points.
- **Growth** = (1 + 4%) to the power of years after 2025, the same rate as the SBTi business-as-usual path.

| Hazard | Applies to | 1.0°C | 1.5°C | 2.0°C | 4.0°C | Ratio at 1.6 | Ratio at 2.0 |
|---|---|---:|---:|---:|---:|---:|---:|
| heat | frequency | 2.8 | 4.1 | 5.6 | 9.4 | 1.438 | 1.830 |
| flood | frequency | 1.3 | 1.5 | 1.7 | 2.7 | 1.149 | 1.269 |
| water | frequency | 1.7 | 2.0 | 2.4 | 4.1 | 1.182 | 1.364 |
| cyclone | severity | 1.0 | 1.1 | 1.13 | 1.2 | 1.084 | 1.108 |
| coastal | frequency | 1.0 | 1.3 | 1.7 | 3.0 | 1.302 | 1.604 |

## 5. Transition risk

- Scope 1 cost = tCO2e x price x (1 - free allocation) x covered.
- Scope 2 cost = tCO2e x price x 80% tariff pass-through x covered.
- Both x (1 - customer pass-through, 0% in the base case).
- Price in rupees = NGFS US$2010 price x 1.4386 (US CPI, 2010 to 2024) x 83.6693 INR per USD (RBI, 2024 average) = 120.37 rupees per US$2010.
- Emissions: business as usual and the SBTi plan from my SBTi case study (BAU +4% a year).

| Scenario | Year | Warming°C | US$2010/t | Rs/t | Covered | Free allocation |
|---|---:|---:|---:|---:|---|---:|
| Net Zero 2050 | 2030 | 1.5 | 60 | 7,222 | Yes | 70% |
| Net Zero 2050 | 2040 | 1.6 | 200 | 24,073 | Yes | 40% |
| Net Zero 2050 | 2050 | 1.6 | 450 | 54,165 | Yes | 0% |
| Delayed Transition | 2030 | 1.5 | 10 | 1,204 | No | 70% |
| Delayed Transition | 2040 | 1.7 | 250 | 30,092 | Yes | 40% |
| Delayed Transition | 2050 | 1.8 | 500 | 60,183 | Yes | 0% |
| Current Policies | 2030 | 1.5 | 10 | 1,204 | No | 70% |
| Current Policies | 2040 | 1.8 | 15 | 1,805 | No | 40% |
| Current Policies | 2050 | 2.0 | 20 | 2,407 | No | 0% |

## 6. Results (INR crore)

| Scenario | Year | Case | Physical | Carbon cost | Total | % of EBITDA |
|---|---:|---|---:|---:|---:|---:|
| Net Zero 2050 | 2030 | BAU | 12.91 | 249.60 | 262.51 | 27.6% |
| Net Zero 2050 | 2030 | Plan | 12.91 | 145.70 | 158.61 | 16.7% |
| Net Zero 2050 | 2040 | BAU | 20.57 | 1,505.94 | 1,526.50 | 108.6% |
| Net Zero 2050 | 2040 | Plan | 20.57 | 216.76 | 237.33 | 16.9% |
| Net Zero 2050 | 2050 | BAU | 30.44 | 6,371.34 | 6,401.78 | 307.6% |
| Net Zero 2050 | 2050 | Plan | 30.44 | 481.97 | 512.41 | 24.6% |
| Delayed Transition | 2030 | BAU | 12.91 | 0.00 | 12.91 | 1.4% |
| Delayed Transition | 2030 | Plan | 12.91 | 0.00 | 12.91 | 1.4% |
| Delayed Transition | 2040 | BAU | 22.02 | 1,882.42 | 1,904.44 | 135.5% |
| Delayed Transition | 2040 | Plan | 22.02 | 270.95 | 292.97 | 20.8% |
| Delayed Transition | 2050 | BAU | 34.74 | 7,079.26 | 7,114.01 | 341.9% |
| Delayed Transition | 2050 | Plan | 34.74 | 535.52 | 570.27 | 27.4% |
| Current Policies | 2030 | BAU | 12.91 | 0.00 | 12.91 | 1.4% |
| Current Policies | 2030 | Plan | 12.91 | 0.00 | 12.91 | 1.4% |
| Current Policies | 2040 | BAU | 23.47 | 0.00 | 23.47 | 1.7% |
| Current Policies | 2040 | Plan | 23.47 | 0.00 | 23.47 | 1.7% |
| Current Policies | 2050 | BAU | 39.04 | 0.00 | 39.04 | 1.9% |
| Current Policies | 2050 | Plan | 39.04 | 0.00 | 39.04 | 1.9% |

Severe event: 30 days of lost output and 5% of site PPE at the Atul site = Rs 147.85 crore.

## 7. Sensitivity (Net Zero 2050, 2040, SBTi plan; base 16.9% of EBITDA)

| Driver | Low case | High case |
|---|---:|---:|
| Carbon price -50% / +50% | 9.2% | 24.6% |
| Free allocation in 2040: 60% / 20% | 11.7% | 22.0% |
| SBTi plan delivers 100% / 75% of its cuts | 16.9% | 39.8% |
| Customer pass-through: 50% / 0% | 9.2% | 16.9% |
| Growth: 6% / 2% a year | 13.0% | 22.1% |
| Physical impacts: half / double | 16.3% | 18.1% |

## 8. Assumptions

| ID | Item | Value | Why |
|---|---|---|---|
| A1 | p_high | 0.1 per year | ThinkHazard High: a damaging event at least once in 10 years. |
| A2 | p_medium | 0.02 per year | ThinkHazard Medium: about a 20% chance in 10 years. |
| A3 | p_low | 0.001 per year | ThinkHazard Low: about a 1% chance in 10 years. |
| A4 | p_very_low | 0.0002 per year | ThinkHazard Very low: below Low; set at one fifth of Low. |
| A5 | coastal_downtime | 14.0 days | Two weeks of lost output per damaging coastal flood, as in the double materiality case study (A5). |
| A6 | coastal_damage | 0.02 share of site PPE | Repair cost per coastal flood. |
| A7 | flood_downtime | 7.0 days | One week per river or urban flood. |
| A8 | flood_damage | 0.01 share of site PPE | Repair cost per flood. |
| A9 | cyclone_downtime | 4.0 days | Shutdown and restart around a cyclone warning. |
| A10 | cyclone_damage | 0.005 share of site PPE | Roof, cladding and power line damage. |
| A11 | water_curtail_days | 60.0 days | Length of a drought curtailment. |
| A12 | water_curtail_share | 0.1 share of output | Share of site output lost while water is rationed. |
| A13 | heat_base_loss | 0.05 share of hours | National working hours lost to heat today; between ILO 4.3% (1995) and 5.8% (2030). |
| A14 | heat_industry_factor | 0.25 factor | Chemical plant work is mostly indoor and shaded, so a quarter of the national average (ILO: losses are mostly in agriculture and construction). |
| A15 | growth | 0.04 per year | Business grows 4% a year, the same rate as the SBTi business-as-usual path. Applied to EBITDA and to physical losses. |
| A16 | scope2_passthrough | 0.8 share | Share of the power sector's carbon cost passed on in Atul's power tariff. |
| A17 | customer_passthrough | 0.0 share | Share of carbon cost passed to customers. Zero shows gross exposure. Tested at 50% in sensitivity. |
| A18 | severe_downtime | 30.0 days | Severe (about 1-in-100-year) cyclone with storm surge at the Atul site. |
| A19 | severe_damage | 0.05 share of site PPE | Repair cost of the severe event. |

## 9. How it compares with a real climate risk disclosure

I compared the method with Coromandel International's TCFD report for FY2024-25, a published scenario analysis by an Indian chemicals and fertiliser maker.

| Point | Coromandel (published) | This case study |
|---|---|---|
| Scenarios | IEA NZE and STEPS for transition; SSP1-2.6, SSP2-4.5 and SSP5-8.5 for physical | NGFS Net Zero 2050, Delayed Transition and Current Policies, with warming from IPCC AR6 |
| Sites | 18 locations, desktop review and workshops | 5 plants, ThinkHazard district levels scaled by site factors |
| Money | Qualitative ratings; reports actual losses (heatwaves Rs 5.65 lakh, water stress Rs 31.56 lakh) | Expected loss, a severe event and carbon cost in INR crore and % of EBITDA to 2050 |
| Carbon price | None | NGFS price paths converted to rupees, with coverage and free allocation |
| High warming case | SSP5-8.5 (about 4.4°C by 2100) | Current Policies peaks at 2.0°C by 2050; no 4°C case |

What this shows:

- Coromandel shows that Indian companies are publishing scenario analysis, but in words and ratings. This model puts both risks in rupees. IFRS S2 lets a company pick an approach that fits its situation, and money figures make the resilience assessment easier to test.
- Coromandel tests a very high warming case (SSP5-8.5). My worst physical case is 2.0°C by 2050. A next step is a high warming stress case to 2050 and 2100.
- The NGFS November 2025 note covers only Net Zero 2050, Current Policies and Fragmented World. Delayed Transition comes from Phase V (November 2024). The NZ2050 price ranges match the note: US$100 to 260 in 2030, 320 to 430 in 2040 and 500 to 1,250 in 2050 (US$2010).
- Correction, December 2026: an earlier version said Atul has no plant in the CCTS. The final GEI target notification (G.S.R. 739(E), 8 October 2025) lists Atul's chlor-alkali plant at Valsad (CNAOE001GJ). Baseline output is 33,632 tonnes of equivalent product at 2.982 tCO2e a tonne, with targets of 2.9134 for FY2025-26 and 2.7342 for FY2026-27. A no-change shortfall of about 8,334 credits costs Rs 0.83 crore at Rs 1,000, so the results do not move.

## 10. Checks

The workbook calculates every site, hazard, scenario and year with live formulas. The Checks sheet compares 113 values with `climate_risk.py`. All pass. `climate_risk.checks()` runs 8 more tests in Python.
