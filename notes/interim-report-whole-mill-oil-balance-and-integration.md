---
title: Interim report — whole-mill-oil-balance-and-integration
id: interim-report-whole-mill-oil-balance-and-integration
tags:
- china-paper-industrial-oils-4bd8c2
- locus-whole-mill-oil-balance-and-integration
created: '2026-12-04T17:37:02.885961Z'
updated: '2026-12-05T05:51:54.155776Z'
status: review
type: interim
deprecated: false
summary: 'Reject blanket integration uplift: CHP crosses fibre segments; OEM compressor
  schedules anchor additive asset scenarios, but no Chinese auxiliary purchase intensity
  verified. Illustrative additions1.4–4.8kL/site/year are assumptions, not measured
  market bounds.'
---

# Interim report: whole-mill-oil-balance-and-integration

**Locus question:** How much annual hydraulic, gear, compressor and turbine oil must be added beyond paper-machine circulation for integrated pulp/CHP mills versus purchased-pulp or recycled-paper mills?
**Flavor:** synthesis (convergent evidence with explicitly assumed numerical scenarios)

## What the corpus already said

Huazhong Shanying's packaging-paper base has 1.45 Mt/year paper capacity, 120 MW cogeneration and 30 MW solid-waste generation. This directly defeats the shortcut that recycled-paper mills have no power-generation lubrication scope. [[shanying-international-2]] Nine Dragons identifies captive boilers across bases and pulp/recovery installations at Hubei, Beihai, Chongqing, Shenyang and Dongguan; its source analysis finds no lubricant quantities. [[source-analysis-nine-dragons-fy2026-esg]] Qingshan's historical tender distinguishes hydraulic, circulation, paper-machine and gear oils, but extracted quantities are packaging sizes rather than annual purchases. [[2012gy095油品采购招标公告-福建省青山纸业股份有限公司]] Its 2025 woodyard tender verifies an 80t hydraulic tipper with 45kW drive and 25MPa pumps, without oil tank volume. [[2025sb237-备料分厂3液压翻板机安全技术提升改造招标文件-福建省青山纸业股份有限公司]] Lee and Man's pulp and paper capacities describe successive stages; its mixed used-oil/paint/liquid waste is unusable as lubricant purchases. [[source-analysis-lee-and-man-2025-capacity-and-geography]] Corpus evidence was read through CLI; initial batch truncation was recovered for the woodyard tender. No matching structured-claims files were identified in the temp inventory searched.

## What the new sources say

### Compressor OEM schedule and capacities

[[ga-90-ga-110-ga-132-ga-160-ga-200-ga-250-ga-315]] is Atlas Copco's original instruction book No.2920 1475 06, March2010, hosted on a third-party electrical supplier site. Relevant maintenance, oil-system and technical-data sections were read; unrelated controller/programming chapters were not read in full. At printed p91, maintenance distinguishes yearly/4000h Roto-Inject oil changes from yearly/8000h Roto-Xtend changes. The separate separator replacement is two-yearly/8000h, and must not be confused with oil life. Short verbatim anchor: “If Roto-Xtend Duty Fluid is used, change oil”.

The 50Hz data table lists air-cooled GA90/110/132/160/200/250 capacities of 69/75/93/100/130/130L; water-cooled capacities differ. At assumed8000 operating hours/year a GA110 with75L yields75L/year at8000h or150L/year at4000h before leakage, flush and filter-service losses. These are engineering annualizations, not measured purchases. Four such operating compressors imply300–600L/year. Four is an assumption, and this calculation does not establish that Chinese paper mills use this model. Oil-free compressor air delivery also does not necessarily mean zero gearbox/bearing oil; identify the actual lubrication system before assigning zero.

### Chinese turbine-oil replacement guidance

[[中国石化润滑油公司长城润滑油中国品牌润滑油]] is Sinopec/Great Wall guidance dated22April2019. Full fetched body read. It reports a domestic turbine-oil charge used seventeen years and discusses comprehensive condition judgment rather than mechanically replacing oil on one isolated indicator. Its old standards references must not be described as current law. This is supplier technical guidance and selected examples, not an empirical service-life distribution for Chinese pulp mills. It supplies neither reservoir volume nor annual makeup rate. It does support a consequential inference: adding a captive turbine adds an oil inventory, but does not mean that inventory is purchased every year.

### Search and access audit

Academic CLI search for pulp/paper/compressor/turbine lubrication returned40 mixed OpenAlex/Crossref records, with no directly usable annual auxiliary-oil balance. CLI web research returned NO_SEARCH because the configured crawl4ai provider cannot search. Built-in search then identified official Flender7300 guidance (search excerpt: mineral10,000h/max2years, synthetic20,000h/max4years), but CLI fetch failed with download-start/empty content and the source was not read. Therefore those numbers are NOT used as validated inputs here. Sinopec and compressor manual were the two successful new source fetches. Four distinct URLs attempted including Flender and Plant.ca turbine-system article; Plant.ca failed database access, not treated as source evidence. No bot protection was bypassed. The budget of10 is a maximum; further speculative fetching was stopped once it became clear no site-level equipment count was available.

## Evidence synthesis

Integration has two independent axes: fibre preparation/pulp manufacture and heat/power ownership. Purchased-pulp or recycled-fibre papermaking can still have captive generation. Virgin chemical-pulp integration adds woodyard, pulping and recovery equipment, whereas TMP has a different mechanical train. A single virgin/recycled multiplier is structurally inadequate. The model should record PM systems, stock preparation/hydraulics, non-PM gearboxes, compressed air, and captive utilities once per physical site. Recovery boilers supply energy but must not be counted as independent oil-consuming turbines if the same steam turbine is already in the utility register.

Annual recurrent auxiliary demand in litres is A=sum[V_i/T_i+M_i], where V is operating fill, T effective replacement years (respecting calendar and hour limits), and M net makeup excluding scheduled replacements. Add service/flush losses only if separately measured. First fill is a separate commissioning purchase; warehouses and spare stock are not annual consumption. Convert to tonnes with actual product densities; an illustrative0.87kg/L is a scenario assumption. Reconcile purchases with opening/closing stocks before treating deliveries as consumption. Do not separately add gearboxes already lubricated by the PM circulation system.

### Transparent illustrative auxiliary scenarios, not measured Chinese intensities

The table uses the SAME hypothetical paper-machine package at all archetypes and isolates auxiliary additions. Every hydraulic/gear/turbine inventory, drain period and makeup percentage below is an analyst assumption. Only compressor fill/drain anchors derive from the cited manual. Each row is an example of a different asset register, NOT a national lower/upper bound or typical mill.

| Auxiliary block | Assumed inventory and renewal rule | Added L/year |
|---|---|---:|
| Basic papermaking hydraulics | 2,000L;3yr;5% net annual makeup | 766.7 |
| Basic non-PM gearboxes | 1,000L;3yr;2% makeup | 353.3 |
| Basic compressed air | four GA110-equivalent75L units;8000h/year;4000–8000h drains | 300–600 |
| Extra pulping hydraulics | 3,000L;3yr;5% makeup | 1,150 |
| Extra pulping non-PM gearboxes | 2,000L;3yr;2% makeup | 706.7 |
| Captive turbine lubrication | 10,000L;10yr;2% makeup | 1,200 |

Purchased-pulp/recycled-paper example WITHOUT CHP:1,420–1,720L/year auxiliary addition. Same mill WITH illustrative turbine:2,620–2,920L/year. Pulp-integrated WITH the same turbine and additional pulping blocks:4,476.7–4,776.7L/year. At assumed0.87kg/L these are1.24–1.50,2.28–2.54,and3.89–4.16t/year respectively. These do not imply that actual integrated mills have these inventories or only four compressors.

Sensitivity is more useful than an arbitrary national uplift. Replacing the assumed10year turbine drain with5years adds1,000L/year;20years subtracts500L/year. Raising turbine makeup from2% to5% adds300L/year. Each additional GA110-equivalent operating8000h adds75–150L/year before losses. Doubling all assumed hydraulics and non-PM gear inventories doubles their contribution. In the parent's separate illustrative PM base10,000L/year, these auxiliary examples imply+14–17%,+26–29%,or+45–48%; with PM6,000L/year the same additions become+24–29%,+44–49%,or+75–80%. Thus even a seemingly precise uplift changes with the PM renewal denominator. Do not sell these percentages as empirical China market coefficients.

Pulp and finished paper output stay separate. Add physically distinct pulping equipment demand to the site sum, without adding internal pulp tonnes to final paper tonnes. For a standalone market-pulp mill, calculate the pulp train and utilities directly; there is no justification to impute a paper machine. If shared utilities also serve an industrial park, include only lubricant purchased by the target buyer or an explicitly allocated share, and exclude those utilities from another site total.

## Open questions

- Site-level hydraulic/gear/turbine operating fills, counts and net makeup rates are unverified. No sourced national auxiliary multiplier or kg/t intensity emerged.
- Which captive power plants are purchased through a separate legal entity, and what external-park share should be allocated out?
- Can a representative sample of actual annual purchases be linked to equipment registers and stock reconciliation, segmented by fibre process and CHP ownership?
- A follow-up should obtain current OEM/maintenance records for the named Huazhong or Qingshan utility train, rather than infer litres from MW. Old Sinopec guidance supplies mechanism, not present-day population averages.

## Sources

1. [[shanying-international-2]] — Shanying base introduction.
2. [[source-analysis-nine-dragons-fy2026-esg]] — Nine Dragons integration and utilities analysis.
3. [[2012gy095油品采购招标公告-福建省青山纸业股份有限公司]] — Qingshan oil-family tender.
4. [[2025sb237-备料分厂3液压翻板机安全技术提升改造招标文件-福建省青山纸业股份有限公司]] — Qingshan woodyard hydraulics.
5. [[source-analysis-lee-and-man-2025-capacity-and-geography]] — Lee and Man capacity and perimeter analysis.
6. [[ga-90-ga-110-ga-132-ga-160-ga-200-ga-250-ga-315]] — Atlas Copco instruction book2010, supplier-hosted copy.
7. [[中国石化润滑油公司长城润滑油中国品牌润滑油]] — Sinopec turbine-oil guidance2019.

## Committed position

Estimate China's industrial-oil opportunity by adding separately identified equipment blocks at each physical site; reject a universal integrated-mill uplift. The load-bearing reason is that captive power demonstrably exists at packaging-paper bases, while turbine replacement is condition dependent and compressor renewal follows a different, hour-based cycle. The illustrative auxiliary additions of1.4–4.8thousandL/year establish the arithmetic of transparent scenarios only; they do not establish the size of Chinese demand. Commercial prioritization should flag actual CHP and pulp/recovery ownership independently and request fills plus twelve-month makeup/change records before assigning site volumes. Until those asset weights are measured, national extrapolation must preserve an explicitly uncertain auxiliary term rather than conceal it inside a kg/t coefficient.

- **Position:** Auxiliary oils require an additive site-equipment model with independent pulp and CHP flags; no measured national uplift is supported.
- **Confidence:** High (>80%) for model structure and the rejection of a universal factor; low (30–50%) for relevance of the illustrative numerical inventory choices to any actual Chinese population.
- **Boundary conditions:** Applies to fresh industrial lubricating oils, excluding fuel, process oils, grease and mobile-equipment engine oils; incremental gearboxes must lie outside PM circulation boundaries. Asset inventories, product density and operating hours require local validation.
- **What would change this position:** A representative, stock-reconciled Chinese mill sample demonstrating stable auxiliary/PM purchase ratios within fibre-and-CHP strata, with narrow dispersion and validated equipment scope, could justify measured segment multipliers. Actual OEM tank records would immediately replace all assumed auxiliary inventories.
- **Evidence weight:** Two primary corporate integration disclosures plus one primary woodyard tender establish extra assets; one OEM manual establishes compressor fill/schedules; one historical supplier guidance establishes turbine condition dependence. Zero measured Chinese whole-mill auxiliary fresh-oil balances; all proposed national weightings remain unsupported.
