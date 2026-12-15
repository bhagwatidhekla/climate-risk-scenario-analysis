# Climate risk scenario analysis

How much could climate change cost a specialty chemicals maker, from floods and cyclones at its plants and from a carbon price on its emissions, under three NGFS scenarios to 2050?

The worked example is **Atul Ltd**, using its public FY2025-26 annual report and BRSR, district hazard levels from ThinkHazard and the decarbonisation pathway from my SBTi case study. Site shares, impacts and scenario prices are labelled assumptions. This is an independent learning project on public data. No client or employer data is used.

![Total climate cost as a share of EBITDA](outputs/fig4_total_cost_pct.png)

## Headline results

| Item | Result |
|---|---|
| Physical expected loss today | Rs 7.76 crore a year (1.0% of EBITDA) |
| One severe cyclone with surge at the Atul site | Rs 147.8 crore (18.9% of EBITDA) |
| Physical loss in 2050, Current Policies | Rs 39.0 crore a year |
| Net Zero 2050, 2030: total cost, business as usual / SBTi plan | 27.6% / 16.7% of EBITDA |
| Net Zero 2050, 2040: total cost, business as usual / SBTi plan | 108.6% / 16.9% of EBITDA |
| Carbon cost avoided by the SBTi plan in 2050, Net Zero 2050 | Rs 5,889.4 crore a year |
| Checks, Excel against Python | 113 of 113 pass |

### Plants and hazards (ThinkHazard levels; expected loss today in INR crore)

| Site | District | Coastal flood | River or urban flood | Cyclone | Water scarcity | Extreme heat | Loss today |
|---|---|---|---|---|---|---|---:|
| Atul (Valsad) | Valsad | High | Medium | High | Medium | High | 4.50 |
| Ankleshwar | Bharuch | High | Medium | High | High | High | 1.63 |
| Panoli | Bharuch | High | Medium | High | High | High | 0.64 |
| Tarapur | Palghar | High | High | High | Medium | High | 0.71 |
| Ambernath | Thane | High | High | High | Medium | High | 0.28 |

The full list, with what would change each answer, is in [outputs/findings.md](outputs/findings.md).

## What's inside

| Path | What it is |
|---|---|
| `model/Atul_climate_risk_scenario_model.xlsx` | Workbook with live formulas: inputs, assumptions, sites, IPCC multipliers, scenarios, emissions, physical and transition calculations, outputs, sensitivity, data issues and 113 checks against Python |
| `climate_risk.py`, `charts.py` | Python engine and charts that give the same numbers |
| `atul_climate_risk.ipynb` | Notebook that runs the calculation step by step |
| `data/` | Sites, inputs with sources, IPCC multipliers, scenario paths, emissions paths and labelled assumptions |
| `report/Atul_Climate_Risk_Methodology_Report.docx` and `.pdf` | Methodology report |
| `report/Atul_Climate_Risk_Deck.pptx` and `.pdf` | 13-slide summary deck |
| `outputs/` | Result tables (CSV), six charts and findings |

## How to run

```bash
pip install -r requirements.txt
python climate_risk.py   # rebuilds outputs/*.csv and prints the checks
python charts.py         # rebuilds the six charts
jupyter notebook atul_climate_risk.ipynb
```

Open the workbook in Excel. Blue cells are inputs. Change a value and every sheet updates.

## Standards and sources

| Source | Used for |
|---|---|
| IFRS S2 Climate-related Disclosures (ISSB, issued June 2023, effective 1 January 2024); amendments to greenhouse gas disclosures (December 2025, effective 1 January 2027) | Physical and transition risk, scenario analysis and climate resilience (paragraphs 10 to 22) |
| TCFD Recommendations of the Task Force on Climate-related Financial Disclosures (June 2017) | Risk types (acute, chronic, policy, market) and the 2°C or lower scenario |
| NGFS Climate Scenarios, Phase V (November 2024), and scenario narratives note (November 2025) | Three scenarios, carbon price ranges and warming outcomes. The November 2025 note covers Net Zero 2050, Current Policies and Fragmented World; Delayed Transition comes from Phase V |
| IPCC AR6 Working Group I, Summary for Policymakers (August 2021) | Warming today and by scenario; change in heat, rain and drought (Figure SPM.6) |
| ThinkHazard (GFDRR), district reports, read December 2026 | Hazard levels for the five plant districts |
| ILO, Working on a Warmer Planet (1 July 2019) | Working hours lost to heat stress in India |
| Carbon Credit Trading Scheme, 2023 (S.O. 2825(E)) and GEI Target Rules, 2025 (G.S.R. 739(E), 8 October 2025), with the January 2026 notification of new sectors | Atul's chlor-alkali plant at Valsad is an obligated entity (CNAOE001GJ): baseline 2.9820, targets 2.9134 (FY2025-26) and 2.7342 (FY2026-27) tCO2e per tonne of equivalent product |
| Coromandel International, TCFD report FY2024-25 | Peer comparison: an Indian chemicals and fertiliser maker that publishes a scenario analysis |

## Note

This is an independent learning project built on Atul Ltd's public FY2025-26 disclosures and public hazard and scenario data. It is not affiliated with or endorsed by Atul Ltd and it is not investment advice. Site-level results rest on labelled assumptions.
