---
title: Interim report — capacity-growth-versus-oil-renewal
id: interim-report-capacity-growth-versus-oil-renewal
tags:
- china-paper-industrial-oils-4bd8c2
- locus-capacity-growth-versus-oil-renewal
created: '2026-12-04T17:37:12.612547Z'
updated: '2026-12-05T05:51:54.159342Z'
status: review
type: interim
deprecated: false
summary: Renewal and inventory decouple paper output from oil purchases; conditional
  circulation-only2.49/4.15/13.10kt/y with explicit unsupported fleet parameters;10%
  inventory growth offset by5to5.64year drains at5% topup.
---

# Interim report: capacity-growth-versus-oil-renewal

**Locus question:** Under which machine-age, leakage and maintenance assumptions does Chinese capacity growth increase annual fresh-oil demand, and when can longer drain life offset it?
**Flavor:** dialectical

## What the corpus already said

The historical STLE/Afton engineering article gives wet/dry inventories up to 25,000/40,000 L, typical five-year oil life, Voith typical 20,000+20,000 L systems and older-machine leakage replacement up to 300 L/week [[t-r-i-b-o-l-o-g-y-l-u-b-r-i-c-at-i-o-n-t-e-c-h-n-o-l-o-g-y]]. Selected Mobil US cases demonstrate over 18 years without replacement and a separate dryer system over ten years with annual top-up of 5% [[efficient-lubricant]]. Shell reports one-to-four-year extension in soft roller bearings, not a mill-wide coefficient [[read-our-winning-case-studies-shell-global]]. Structured claims confirm these are different systems and populations, not conflicting measurements of the same fleet. None establishes a Chinese mean or national regime weights.

## What the new sources say

### SKF/Safematic, 2007: smaller inventories and longer intervals

Fully read [[improved-lubrication-in-paper-machines-evolution]]. Primary supplier technical article reports a joint study with Tampere University of Technology. Its important result is a 30–50% reduction in total system oil through improved reservoir circulation, rather than a claimed identical reduction in annual purchases. At UPM Tervasaari PM5, a named practitioner reports the tank reduced from 8 to 3 cubic metres with the same flow. The article separately gives a five-to-ten-year change interval. These are engineering and named-case anchors, not China penetration statistics. Reservoir volume is not automatically full working inventory including piping.

The mechanisms are separable: poor tank circulation, water ingress and air promote oil degradation; dewatering, deaeration and controlled cold startup reduce deterioration and overflow. The source's water-saturation percentages must not be interpreted as mass-percent water. Its bearing recommendation of 200 ppm is not a universal oil condemnation standard.

### Valmet, 2015: first fill and flushing

Fully read [[maintain-the-machine-lubrication-system-for-troublefree-operation]]. OEM guidance calls for flushing on initial startup and after major maintenance. Flushing oil must be compatible; pure ISO VG68 base oil is mentioned if supplier information is unavailable. Thus startup can create demand beyond operating inventory, but there is no sourced flushing multiplier. The article's circulation flow checks are operating requirements, not consumptive litres per minute. No annual oil purchase figure or general drain interval is provided.

### Zhang Chunhui/Sinopec Great Wall research centre, 2003

Fully read [[全面润滑管理及对造纸行业发展的影响]], a conference-related article attributed to the research centre director and reproduced on paper.com.cn. It describes older-machine leakage and historically uneven Chinese lubrication management. For products marketed then, mineral circulation oil had intervals over 1.5 years and synthetic over 2.5 years. These are historical supplier performance statements, not measured 2026 Chinese averages or a maximum safe drain life. They demonstrate that the short-life regime was commercially relevant in China, while providing no adoption distribution today. The article also distinguishes hydraulic, gear, grease and circulation applications.

### SKF/Papcel, 2018

Fully read [[a-partnership-for-paper-evolution]]. Russian wallpaper PM6 was designed for 45,000 tonnes/year; its projected oil tank was halved through Flowline. This provides a second project showing design changes decouple output and inventory. The source's combined energy/oil cost claims cannot be used as annual oil-volume reductions. This small specialty machine is not interchangeable with the large-machine 40,000 L anchor.

### Retrieval audit

Twelve distinct additional URLs attempted, four newly fetched sources fully read and used above. A fifth fetched handbook [[rolling-bearings]] is 62,986 words and was not fully read: it is excluded from substantive inference and should be assigned source-analysis if needed. Other attempted URLs include lubricant-analysis service sheet (DNS failure), Vogel system brochure (timeout), Chinese thesis record, SKF issue21, standards registry, machinery-news Sinopec story (TLS rejected), and 2026 PTI/SKF article. Initial batch commands also encountered database permissions; approved retries recovered the four sources above. Search snippets from unavailable documents are not treated as verified evidence. No TLS bypass or bot workaround was attempted. Scholar search preceded web discovery; its broad results were largely irrelevant general lubrication/engine literature.

## Evidence synthesis

### Position A: installed systems and leakage create recurring demand

The strongest case is physical mass balance. A 40,000 L circulation inventory fully replaced every five years creates 8,000 L/year of averaged renewal even before leakage. At 300 L/week, an old system additionally needs 15,600 L/year. A nominally long drain life does not eliminate these loss replacements. Higher production intensity can raise thermal stress, contamination and operating hours. These are causal channels, not a proven linear relationship to tonnes of paper. Historic Chinese evidence supports maintenance heterogeneity, but cannot quantify its present distribution.

### Position B: design and condition monitoring can offset growth

The strongest evidence is actual long operation without reservoir changes in Mobil's selected cases and SKF's named five-to-ten-year regime. Smaller reservoirs create another independent reduction in first fill and periodic refill. These cases defeat an assumption that reservoir capacity is purchased every year. They do not prove all Chinese systems can or should run ten years. Condition monitoring, lubricant suitability, water control and maintenance are boundary conditions. Heavy top-up itself replenishes additives, so drain interval and leakage are not independent biological constants: observed T already includes the benefits of the actual top-up regime.

### Transparent oil balance

For each equipment system j, define working oil inventory I_j (litres), net loss/top-up rate r_j (fraction of I/year, excluding scheduled refill), observed effective interval T_j (years), and fresh replacement fraction f_j per scheduled intervention. Long-run recurrent new-oil use is:

**D_core = Σ I_j(r_j + f_j/T_j).**

This adds distinct outflows: loss replacement plus oil discarded/replaced at drain. Do not add a separate additive-replenishment credit; its effect is already embodied in T. Do not count scheduled refill again in r. If actual purchase data already include drains and top-ups, use those directly instead of adding this modeled quantity. Reclaimed oil returned to service is not new oil; f must reflect only fresh replacement. Sampling, filter retained oil, spills and exceptional maintenance must either be in measured r or added once as a separate identified term. First fill F_new=Σnew I_j is a separate commissioning quantity; flushing is a separately measured addition with no supported universal multiplier. Warehouse stock changes reconcile procurement and use: purchases=use+closing stock−opening stock.

The model is annualized across a staggered fleet. A particular site can purchase no drain refill for several years and a full batch in the drain year. Calendar interval and operating-hour interval must be distinguished for idled mills. Nameplate capacity is not production and neither is installed oil inventory.

### Low/base/high circulation-only scenarios

Keep I=40,000 L fixed to expose renewal uncertainty, using the historical Voith typical wet+dry anchor. All rows are hypothetical combinations across sources, not observed complete machines or Chinese quantiles. f=1 throughout.

| Parameter/result | Low recurring demand | Base illustration | High recurring demand |
|---|---:|---:|---:|
| Effective T, years | 10 | 5 | 2.5 |
| Net top-up | 5% inventory/year | 5% inventory/year | 300 L/week |
| Scheduled refill, L/year | 4,000 | 8,000 | 16,000 |
| Top-up, L/year | 2,000 | 2,000 | 15,600 |
| Total, L/year | 6,000 | 10,000 | 31,600 |
| Annual fresh fraction | 15% | 25% | 79% |

Ten-year life is supported as possible by SKF/Mobil; five-year is historical OEM engineering; 2.5-year is a deliberately conservative illustrative choice based on the historical synthetic product lower-bound statement, not an observed current average. The 5% top-up and 300 L/week are from different foreign examples; the high row combines short life and heavy leakage as a stress case. It is not a universal upper bound. An observed ten-year window without any complete drain would purchase only 2,000 L/year at 5% top-up; 6,000 is a long-run scenario assuming a change at ten years, not the measured Mobil customer's annual purchase.

### Conditional national order of magnitude

Use the orchestrator's CPA 2025 paper/board output of 141.35 Mt as the scaling denominator, not capacity and not additive pulp tonnes. Assume explicitly an **effective machine output q=0.30 Mt/year**, and **40,000 L working inventory per machine-equivalent**. These are unsupported national parameters; q is an accounting normalizer, not a census of physical Chinese machines. Then N_equiv=141.35/0.30=471.17 and I_total=18.8467 million L. The conditional circulation-only annual demand is **2.827 / 4.712 / 14.889 million L** for the three renewal rows. At an assumed illustrative density 0.88 kg/L, this is **2.49 / 4.15 / 13.10 thousand tonnes/year**. Product-specific density must replace 0.88 for procurement.

This is a conditional calculation, not a statistical market estimate, confidence interval or validated central estimate. It excludes auxiliaries, turbine/compressor/hydraulic circuits outside the modeled circulation systems, grease, flushing and first fills; sibling equipment models must be added by nonoverlapping system boundary. The intensity implied by the base assumptions is 0.0333 L/t paper, but that is an output of the assumed machine model, not independently sourced evidence. Never call it a China average.

Inventory/output sensitivity is at least as important as renewal. If assumed q is 0.20 Mt rather than 0.30, every result rises 50%; if q=0.60, every result halves. Thus the same three renewal assumptions span 1.414–22.333 million L/year across q=0.20–0.60, or 1.24–19.65 kt at illustrative density. These are scenario limits only. If inventory halves under a redesigned lubrication system, modeled refill demand halves at fixed fractional top-up; an absolute leakage rate need not halve. Larger 65,000 L historical inventory would scale the renewal component by 1.625, but should not scale fixed 300 L/week leakage automatically. Segment-specific inventories/output are required before treating tissue, specialty, board and graphic paper as equivalent machines.

### Growth break-even

If actual installed working oil inventory grows g and average annual fresh fraction a=r+f/T changes, total recurrent demand is flat when **a1=a0/(1+g)**. Inventory growth of 5%, 10%, 20% therefore requires fresh-fraction reductions of 4.76%, 9.09%, 16.67%. These thresholds apply to inventory growth, not automatically to output growth.

With f=1, unchanged r=0.05 and T0=5, 10% inventory growth is offset by T1≥1/[(0.05+1/5)/1.10−0.05]=5.641 years, only 12.82% longer. At 20% growth, threshold is6.316 years. If only drain life changes, the leakage floor constrains savings: maximum offsettable inventory growth as T approaches infinity is (r+1/T0)/r−1. For r=0.05,T0=5 it is400%; for a 40,000 L machine at300 L/week (r=0.39),T0=5 it is51.28%. These are mathematical limits, not feasible engineering forecasts. At fixed inventory, T5→10 and r5% reduces annual fraction25%→15%, or40%; it can offset66.7% inventory growth. First-fill demand during expansion still occurs separately in the commissioning year.

## Open questions

- No current Chinese representative distribution of working inventory, effective drain intervals, leakage or oil-treatment adoption was found. This is the main uncertainty, not the numerical precision of production totals.
- Required sales audit: equipment register, working volumes including piping, five years of fresh-oil issues by family, drain dates, top-up logs, reclaimed oil and stock changes. Segment by actual system and age before weighting nationally.
- Budget exhausted at12 distinct attempted URLs. The lengthy SKF handbook needs separate source-analysis; unavailable Chinese thesis and product-case sources could be revisited without treating snippets as evidence.

## Sources

1. [[t-r-i-b-o-l-o-g-y-l-u-b-r-i-c-at-i-o-n-t-e-c-h-n-o-l-o-g-y]] — STLE/Afton paper machine oil,2005.
2. [[efficient-lubricant]] — Mobil forest industry cases,2023 compilation.
3. [[read-our-winning-case-studies-shell-global]] — Shell paper cases.
4. [[improved-lubrication-in-paper-machines-evolution]] — SKF/Safematic,2007.
5. [[maintain-the-machine-lubrication-system-for-troublefree-operation]] — Valmet OEM,2015.
6. [[全面润滑管理及对造纸行业发展的影响]] — Sinopec research-centre director presentation,2003.
7. [[a-partnership-for-paper-evolution]] — SKF/Papcel,2018.

## Committed position

China's paper output is a useful customer-concentration denominator but an inadequate predictor of annual new-oil purchases: the load-bearing reason is that verified operating regimes change both working inventory and renewal frequency independently of paper tonnes. Build the opportunity from installed circuits, leakage replacement and observed drains, with first fills separate. Until Chinese regime weights are measured, publish conditional low/base/high scenarios and present the 2.49/4.15/13.10 kt circulation calculation only alongside its assumed471 machine-equivalents,40,000 L inventories and renewal fractions; there is no evidence for calling its middle row the most likely national estimate. The maintenance opportunity can grow in value while fresh litres per tonne fall, and even10% inventory expansion is mathematically offset by a modest five-to5.64-year interval extension at5% top-up.

- **Position:** use equipment-and-renewal scenarios, never proportional capacity-to-oil extrapolation, for China's annual fresh-oil opportunity.
- **Confidence:** high (>80%) in causal model and rejection of proportional inference; low (30–50%) in national scenario calibration, because machine equivalents and fleet regime weights are assumed.
- **Boundary conditions:** model covers recurrent paper-machine circulation new oil; large machine anchors cannot be generalized to tissue/specialty circuits or integrated pulp/CHP auxiliaries. Long-life operation requires validated lubricant condition and equipment compatibility.
- **What would change this position:** a representative audited Chinese sample linking site output, full system inventories and at least five years of purchases, drains, top-ups and stock changes, showing stable segment-specific oil intensity with narrow dispersion and stable regime weights, would justify output-based scaling. It would also replace the unsupported q parameter and likely shift every national number.
- **Evidence weight:** one historical OEM-attributed engineering compilation, one Chinese historical supplier presentation, two supplier case compilations and two SKF engineering/project accounts support heterogeneity; Valmet confirms commissioning/maintenance boundary. None supplies representative Chinese fleet weights. No contrary population study was located.
