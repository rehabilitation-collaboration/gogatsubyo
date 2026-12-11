# Is Gogatsubyo Real? A 16-Year Analysis of Monthly Suicide Patterns in Japan

**Running title:** Gogatsubyo and monthly suicide patterns in Japan

**Mizuki Shirai, MHS**

Specified Nonprofit Corporation Rehabilitation Collaboration, Suita, Osaka, Japan

**Corresponding author:** Mizuki Shirai, rehabilitation.collaboration@gmail.com

**ORCID:** 0009-0005-3615-0670

## Abstract

**Background:** Gogatsubyo (五月病, "May sickness") is a widely recognized cultural concept in Japan describing psychological maladjustment among new students and employees in May, after the April start of the academic and fiscal year. Whether suicides in Japan rise specifically in May has received little direct study.

**Methods:** We conducted a retrospective ecological study using national suicide statistics from the Japanese Ministry of Health, Labour and Welfare (2009–2024, N=377,688 suicides across 192 monthly observations). Negative binomial regression estimated incidence rate ratios (IRR) for each month relative to December, adjusting for year trend with population offset. Subgroup analyses covered eight age groups and six causes of death. Sensitivity analyses included COVID-19 period exclusion, era comparison, and Newey-West heteroscedasticity- and autocorrelation-consistent (HAC) standard errors.

**Results:** May had the second-highest monthly suicide rate (20.5 per 100,000 person-years; IRR vs. December 1.282, 95% CI 1.192–1.379). In all ages no difference between May and March was detected (IRR=0.993, 95% CI 0.919–1.074); May exceeded March under age 20 (IRR=1.204) and at 80 and over (IRR=1.084). The May IRR was lowest at ages 20–29 (1.237), but not detectably different from that of the other ages combined (ratio 0.961, 95% CI 0.909–1.016); the age groups differed (P=0.003, or 0.025 with a linear trend), mainly because the IRR was highest at 70–79 (1.400). It was also high under age 20 (1.374), a group that includes most university entrants but also school pupils. Work-related suicides were elevated in May (IRR=1.334; 1.513 at ages 20–29), as were those with several other causes, but not detectably above March. Whether school-related suicides exceeded those in December depended on the model (IRR=1.155; P=0.117 in the main analysis, 0.043–0.067 allowing for a 2022 change in recording causes); they were less frequent in May than in March (IRR=0.748). The all-age difference between May and December held in all sensitivity analyses.

**Conclusions:** Suicides in May exceed those in December, but these data show neither a peak specific to May in all ages nor, for all causes combined, a disproportionate rise at ages 20–29. The elevated May rates under age 20 and for work-related suicides among people in their 20s are compatible with gogatsubyo, but neither was confined to May: rates under age 20 were higher in April and September, and work-related suicides were not detectably more frequent than in March. Suicide counts alone neither confirm nor refute the concept, and they cannot capture milder distress.

**Keywords:** gogatsubyo, May sickness, seasonal suicide patterns, Japan, cultural beliefs, negative binomial regression

---

## Correction Notice

This is a corrected version, prepared on December 11, 2026, of the paper first posted on SSRN on July 20, 2026 (abstract ID 7112321). The original version is preserved in the public repository under the tag v1.0-as-posted. The labels C01 to C42 number the individual corrections. Except for numbers quoted from other sources, the numbers in this version are computed from the data and scripts in the public repository.

**Conclusions and title.** The original version concluded that "the gogatsubyo narrative ... is not supported by suicide data". The evidence does not go that far, and the conclusion is now that these data neither confirm nor refute the concept; the title was shortened for the same reason. The original version took the lack of a significant difference between May and March as a demonstration of a shared spring peak; this version reports that no difference was detected, with confidence intervals and results by age (C01). It did not state that the comparison used Poisson regression, under which the difference between April and March is significant, whereas it is not in a negative binomial model (C02); it also misprinted one ratio (C03). It took the low estimate at ages 20–29 as contradicting the prediction, although that estimate is not detectably different from that of the other ages combined (C04), and overlooked that most university entrants are younger than 20, a group with a high May estimate (C05); the limitations did not say that new students and employees cannot be identified in the data (C06). It left the rise in work-related suicides, which had been predicted, out of its conclusions (C07), and stated without a test that this rise was not specific to young adults; a direct comparison points the other way (C08). It described suicides at ages under 20 as following the spring pattern and recommended a focus on March–May for all ages, which the rates by age do not support (C09). It stated that all findings were robust, although only the difference between May and December in all ages had been examined (C10), and that HAC standard errors confirmed robustness, although only the unchanged point estimates had been reported (C11). It did not say that confirmation bias had not been measured (C12), and called the test comprehensive (C13).

**Computation and reporting.** Suicides of unknown age in 2022–2024 had been added to the 80+ group. With this fixed, the May estimate for that group is significant and its interval narrow (C14). Two annual totals came from other tables (C15); the standard deviation and the variance-to-mean ratio were wrong (C16); some values had been rounded twice (C17); the number of comparisons by age was eight in the text and nine in the code (C18); the statsmodels version was wrong (C19); the legends of Figures 2 and 3 described other figures (C20); and several numbers had no code in the repository, which now contains it (C21).

**Description of the data.** The counts are by date of suicide for the whole country, not by place of discovery (C22). The difference from the Vital Statistics exceeds 5% in some months (C23) and changes direction where the tables change from provisional (until 2017) to final (from 2018), so definitions alone do not explain it (C24). December counts from 2018 are incomplete, which makes the May ratios somewhat too high and the estimates by era less stable than stated (C25). December was said to be consistently the lowest month (C26); it was chosen as the reference after seeing the data (C27); and all months were treated as equally long (C28). Suicides with unknown causes (about a quarter) were left out without saying so (C29). The 2022 change in recording causes was misdescribed (C30), was said without basis not to matter (C31), and alters the significance of several results (C32). Counts by sex and cause, and by region, are published for all years, contrary to the original text; they are not reported here (C33).

**Sources and declarations.** The range "35–56%" is not in the cited surveys (C34), which are small convenience samples (C35). The claim of being the first test overlooked earlier work (C36). Three studies were described as consistent with ours, although their results differ or concern something else (C37); the explanation of a contrast with depressive states, attributed to [4, 9], is not in them, and [4] names the stress of new beginnings (C38); Durkheim described a summer peak (C39); and [1] was cited for the definition of gogatsubyo, which it does not mention (C40). The ethics statement cited a provision that does not exist (C41), the disclosure of AI use omitted AI reviews (C42), and the author contributions did not say which parts were produced by Claude.

End of Correction Notice

---

## Introduction

Gogatsubyo (五月病, literally "May sickness") is a Japanese cultural concept describing a syndrome of psychological maladjustment—lethargy, loss of motivation, anxiety, and depressive symptoms—popularly believed to affect new students and employees in the weeks after the April academic and fiscal year transition. The nursing literature has treated it as an acute identity diffusion seen mainly in university entrants, which tends to occur in May–June and September–October [13]. The concept is widely known: in two non-academic surveys, 53% of 300 working members of an online panel aged 20–59 [2] and 50.5% of 202 administrative staff and licensed professionals [3] reported having ever experienced it, although neither sample represents Japanese workers as a whole. The term is widely used in Japanese media, corporate wellness programs, and popular discourse each spring. Despite this high cultural salience, gogatsubyo is, to our knowledge, not a diagnostic category in ICD-11 or DSM-5-TR. Kato and Kanba (2017) discussed a related concept, "modern-type depression" (shin-gata utsu-byo): a situation-dependent depressive state, seen especially in young adults, that tends to be diagnosed as adjustment disorder [1]. They do not mention gogatsubyo.

Despite widespread social recognition, direct evidence about May is limited. A survey of nursing students with a gogatsubyo scale compared June with September, found the lowest scores in first-year students in June, and did not include May [13]. A study of trauma admissions that included 21,637 suicide attempts described them as peaking in May–June and September, without testing the difference from other months [14]. We are not aware of a study that tested whether suicides in Japan peak specifically in May.

The seasonality of suicide is well established internationally. Yu et al. (2020), in a multi-country study of 1,106,820 suicides across 354 communities in 12 countries, demonstrated a spring peak and winter trough in most Northern Hemisphere nations, with Japan, South Korea, and Taiwan exhibiting a bimodal spring-autumn pattern [4]. Within Japan, Matsubayashi et al. (2016) analyzed 108,968 youth suicides (ages 6–26) over 40 years and found that suicides in school-age children peaked sharply at the beginning of academic terms (April and September), though this pattern was absent in 18–26-year-olds [5]. Okumura et al. (2019), using National Database of Health Insurance Claims (NDB) data on 605,982 psychiatric admissions, found that new psychiatric admissions peaked in July, which the authors regarded as preliminary because it was based on two fiscal years [6].

If gogatsubyo were a real phenomenon with population-level impact, we would expect three specific patterns: (1) a May-specific peak distinguishable from the general spring elevation, (2) disproportionate effects in young adults, for whom we took ages 20–29 as the target group because the data do not identify new students or employees, and (3) elevated rates specifically in school- and work-related causes of distress. This study tests all three predictions using 16 years of national suicide statistics from Japan.

---

## Methods

### Study Design

We conducted a retrospective ecological study using population-level monthly suicide data from Japan to examine whether May shows a distinct elevation in suicide rates beyond the known spring seasonal pattern.

### Data Sources

#### Suicide data

Monthly suicide counts by age group and cause of death were obtained from the Ministry of Health, Labour and Welfare (MHLW) "Basic Data on Suicide in Communities" (地域における自殺の基礎資料), which compiles police-reported suicide statistics [7]. We used the national table that counts suicides by date of suicide. Data covered January 2009 to December 2024 (16 years, 192 monthly observations); the tables were provisional for 2009–2017 and final for 2018–2024. The table contains counts by eight age groups (<20, 20–29, 30–39, 40–49, 50–59, 60–69, 70–79, and 80+) and six cause-of-death categories (health problems, family problems, economic/livelihood problems, work-related problems, relationship problems, and school-related problems), besides "other" and "unknown". Causes were unknown for 91,570 suicides (24.2%) and recorded as "other" in 21,441 instances; neither is included in the cause-specific analyses, which therefore cover only suicides with an identified cause. Causes were assigned by police investigation: until 2021, up to three per case on the basis of suicide notes and other documentary evidence; from 2022, up to four per case, including causes inferred from the testimony of family members. With this change the share of suicides with unknown causes fell from 28.0% in 2021 to 12.3% in 2022.

The table was parsed separately for 2009–2021 and for 2022–2024 because its layout changed. Counts by sex and cause are published for all years in another table, which is not used here. The "relationship problems" category was renamed from 男女問題 ("problems between men and women") to 交際問題 ("problems in romantic relationships") in 2022; these were unified in our dataset.

Compared with the Vital Statistics of Japan (人口動態統計) for 2015–2024, monthly totals differed by up to 5.4% of the Vital Statistics count. Our totals were 97.2% of the Vital Statistics in 2015–2017 and, in 2018–2024, 103.3% for January–October but 97.4% for December, probably because suicides discovered in the following year are not included in the final tables. December, our reference month, is therefore undercounted from 2018.

#### Population data

Annual population estimates by age group were obtained from the Statistics Bureau of Japan (総務省統計局) for 2009–2024. These were used as denominators for rate calculations and as offset terms in regression models.

### Statistical Analysis

#### Primary analysis

Negative binomial regression was used to model monthly suicide counts:

> log(E[suicides_m]) = β₀ + Σ β_month × Month(m) + β_year × Year(m) + offset(log(population / 12))

where Month(m) was represented by 11 dummy variables (reference: December), Year(m) was a linear trend (centered at 2009) included to absorb the secular downtrend in suicide rates, and population/12 served as the exposure offset to convert monthly counts to annualized rates. Negative binomial regression was chosen over Poisson regression because the variance of monthly suicide counts substantially exceeded the mean (variance-to-mean ratio = 76.1), indicating overdispersion; a likelihood ratio test comparing the Poisson and negative binomial models confirmed this (P<0.001). All tests were two-sided with a significance level of α = 0.05. December was selected as the reference month because it had the lowest mean suicide rate over the 16 years. A linear specification for year trend was chosen for parsimony; the era comparison sensitivity analysis (below) assessed whether non-linear secular trends affected the seasonal estimates by fitting separate models for three time blocks with distinct suicide rate trajectories. All 192 months were available.

Incidence rate ratios (IRR = exp(β)) with 95% confidence intervals were calculated for each month relative to December. Benjamini-Hochberg (BH) correction was applied to the 11 pairwise comparisons.

#### May versus March comparison

To compare May with March, a separate Poisson model restricted to spring months (March–May) was fitted with month dummies (reference: March) and year trend. Because Poisson standard errors do not allow for overdispersion, in this corrected version we also report a negative binomial model, which was repeated for each age group and for work- and school-related suicides, and the Poisson model with Newey-West heteroscedasticity- and autocorrelation-consistent (HAC) standard errors (maximum 12 lags). A non-significant coefficient means that no difference was detected, not that the two months belong to the same peak.

#### Subgroup analyses

Planned subgroup analyses repeated the primary model separately for each age group (<20, 20–29, 30–39, 40–49, 50–59, 60–69, 70–79, 80+) and each cause-of-death category (work, school, health, family, economic, relationship; 6 comparisons per analysis). Sex-stratified analyses are not reported. BH correction was applied within each analysis family; the age family also included all ages, making 9 comparisons. In this corrected version we added comparisons between age groups. Because suicides at different ages rise and fall together from month to month, these used the share of each group in the suicides of the same month. We tested whether the eight age-specific May IRRs were equal (quasi-Poisson model with a term for each month of the study period; chi-square test), also without the 70–79 group, which had the highest IRR, and estimated the ratio of the May IRR at ages 20–29 to that of the other ages combined and, for work-related suicides, to that at ages 30 and over (quasi-binomial models). These models included month dummies and year indicators; we repeated them with the linear trend in place of the year indicators. We chose these comparisons after seeing the results by age.

#### Sensitivity analyses

Four planned sensitivity analyses were performed. Analyses 1, 2 and 4 examined the all-age comparison of May with December:

1. **COVID-19 exclusion:** Excluding 2020–2023, when pandemic-related social changes may have altered seasonal suicide patterns (N=144 observations).
2. **Era comparison:** Separate models for three time blocks—2009–2014 (post-global-financial-crisis), 2015–2019 (pre-COVID), and 2020–2024 (COVID and post-COVID)—to assess temporal stability.
3. **Young adult cause-specific analysis:** Among 20–29-year-olds, separate models for each cause of death to test whether the gogatsubyo-relevant causes (work, school) show May-specific elevations.
4. **HAC standard errors:** HAC standard errors (maximum 12 lags) were computed using Poisson GLM to assess whether temporal autocorrelation affected inference.

In this corrected version we added: cause-specific models with a step from 2022, or with year indicators, in place of the linear trend alone; the IRRs for work- and school-related suicides with the number of suicides with an identified cause as the denominator; May IRRs after raising the December counts of 2018–2024 to the completeness of January–October of the same year relative to the Vital Statistics; the May IRR for work-related suicides under age 20; and models with person-days instead of equal months as the exposure.

### Ethical Considerations

This study used exclusively publicly available, fully aggregated population-level data from the Japanese Ministry of Health, Labour and Welfare. No individual-level data were accessed. Under the Japanese Ethical Guidelines for Medical and Biological Research Involving Human Subjects (2021; partially amended in 2022 and 2023), research utilizing only existing information that is not information relating to an individual is not subject to the Guidelines (Chapter 1, Part 3, 1.C(ii)). Therefore, ethics committee review was not required, and no institutional review board approval or waiver was sought. This study was conducted in accordance with the principles of the Declaration of Helsinki where applicable to research using aggregate data.

### Software

All analyses were performed using Python 3.14.3 with NumPy, SciPy, statsmodels 0.14.6, and matplotlib. Analysis code is available at https://github.com/rehabilitation-collaboration/gogatsubyo.

---

## Results

### Study Population

The dataset comprised 377,688 suicides over 192 monthly observations (January 2009 to December 2024), with a mean of 1,967.1 suicides per month (SD 386.8). Annual totals declined from 32,712 in 2009 to 20,077 in 2024, reflecting a well-documented secular downtrend in Japanese suicide rates.

### Monthly Suicide Patterns

Monthly suicide rates showed a clear seasonal pattern with a spring peak and winter trough (Table 1, Figure 1). March had the highest mean rate (20.6 per 100,000 person-years), followed by May (20.5), April (19.4), and July (19.2). December had the lowest rate (16.0). The May mean was 28.0% higher than December and only 0.2% lower than March.

### Primary Analysis: Monthly IRR

In negative binomial regression, 10 of 11 months had significantly elevated suicide rates relative to December after BH correction (Table 2). The top three months were March (IRR=1.290, 95% CI 1.200–1.388; P<0.001), May (IRR=1.282, 95% CI 1.192–1.379; P<0.001), and April (IRR=1.213, 95% CI 1.127–1.304; P<0.001). February was the only non-significant month (IRR=1.067; P=0.082). In the Poisson model with HAC standard errors, May remained significantly elevated (IRR=1.280, 95% CI 1.211–1.354) and February also became significant (P=0.005).

### May Versus March

In the spring-restricted Poisson model (reference: March), no difference between May and March was detected (IRR=0.998; P=0.75). The result was the same in the negative binomial model (IRR=0.993, 95% CI 0.919–1.074; P=0.87) and with HAC standard errors (95% CI 0.937–1.062). April was lower than March in the Poisson model (IRR=0.942; P<0.001), also with HAC standard errors (P=0.002), but not significantly so in the negative binomial model (IRR=0.940, 95% CI 0.869–1.015; P=0.12). The comparison of May with March differed by age: May was higher under age 20 (IRR=1.204, 95% CI 1.044–1.388), at 70–79 (IRR=1.075, 95% CI 1.011–1.144) and at 80+ (IRR=1.084, 95% CI 1.024–1.147), whereas the estimate at 20–29 was below 1 (IRR=0.916, 95% CI 0.836–1.003). After BH correction across the eight groups, the differences under age 20 and at 80+ remained significant (both adjusted P=0.043) and that at 70–79 did not (adjusted P=0.058).

### Age-Stratified Analysis

Total suicides by age group over the study period were: <20 (n=10,042), 20–29 (n=40,840), 30–39 (n=49,458), 40–49 (n=62,543), 50–59 (n=66,102), 60–69 (n=59,706), 70–79 (n=50,599), and 80+ (n=37,211); 1,187 cases (0.3%) with unspecified age were excluded from age-stratified analyses. May IRRs were significant in all age groups (Table 3, Figure 2). The 20–29 age group had the lowest point estimate (IRR=1.237, 95% CI 1.127–1.357; P<0.001), but it was not detectably different from that of the other ages combined (ratio 0.961, 95% CI 0.909–1.016; P=0.16), and another age group had the lowest estimate when 2020–2023 were excluded, in 2009–2014, and in 2020–2024. The highest May IRRs were observed in the 70–79 (IRR=1.400; P<0.001) and <20 (IRR=1.374; P<0.001) age groups. The eight May IRRs differed (P=0.003), mainly because of the 70–79 group: without it, no difference was detected (P=0.50). With the linear trend in place of year indicators these results were similar (P=0.21 for ages 20–29, P=0.025 for the eight groups, and P=0.63 without the 70–79 group). Drafts of this version used tests that treat the age groups as independent, which are less sensitive: with the models of Table 3 such a test gives P=0.24 with the linear trend and P=0.040 with year indicators, and a quasi-Poisson form detected no difference with either. In the <20 group rates were low in December, February and March, and those in April and September were higher than in May (Table 1). The IRR of the 80+ group was 1.264 (95% CI 1.184–1.350; P<0.001).

### Cause-Specific Analysis

Total cause-attributed suicides were: health (n=185,408), economic (n=67,942), family (n=57,557), work (n=34,889), relationship (n=13,372), and school (n=6,149). Note that individual suicides may be attributed to multiple causes, so these counts are not mutually exclusive. The May IRR was 1.334 for work-related suicides (95% CI 1.174–1.516; P<0.001), 1.308 for economic (P=0.004), 1.274 for health-related (P<0.001), and 1.214 for family-related causes (95% CI 1.070–1.377; P=0.003) (Table 3). School-related suicides were not significantly elevated in May (IRR=1.155, 95% CI 0.964–1.383; P=0.117), nor were relationship-related suicides (IRR=1.143; P=0.043, non-significant after BH correction). These two results depended on how the 2022 change in recording causes was modeled: with a step from 2022, relationship-related suicides became significant (BH-adjusted P=0.025) and school-related suicides did not (P=0.067); with year indicators, both were significant (school-related P=0.043). Relative to the number of suicides with an identified cause, the May IRR was 1.052 (95% CI 0.979–1.131) for work and 0.913 (95% CI 0.792–1.053) for school; that is, among suicides with an identified cause, the share attributed to work or school was not detectably higher in May than in December. School-related suicides were less frequent in May than in March (IRR=0.748, 95% CI 0.630–0.887; P<0.001).

### Sensitivity Analyses

The all-age difference between May and December held in the analyses of COVID-19 exclusion, eras and HAC standard errors (Tables 2 and 4). These analyses did not examine the findings by age and cause; as noted above, the lowest estimate at ages 20–29 did not hold in several periods.

**COVID-19 exclusion:** Excluding 2020–2023 yielded a May IRR of 1.294 (95% CI 1.199–1.397; P<0.001), virtually identical to the full-period estimate.

**Era comparison:** May IRRs were 1.282 (2009–2014), 1.287 (2015–2019), and 1.274 (2020–2024) (Figure 3). These values are affected by the undercount of December from 2018: with December raised to the completeness of the other months, the IRRs were 1.261 in 2015–2019, 1.196 (95% CI 1.095–1.308) in 2020–2024, and 1.249 (95% CI 1.161–1.344) in the whole period.

**Young adult cause-specific analysis (20–29 age group):** Work-related suicides showed a pronounced May elevation (IRR=1.513, 95% CI 1.314–1.743; P<0.001), representing a 51.3% increase relative to December. The increase was larger than at ages 30 and over when the shares of the two groups in the same months were compared (ratio 1.19, 95% CI 1.03–1.38; P=0.022), but not significantly so with the linear trend in place of year indicators (ratio 1.18, 95% CI 0.999–1.383; P=0.052). The May increase at ages 20–29 also remained relative to suicides with an identified cause (IRR=1.244, 95% CI 1.087–1.424). Under age 20, work-related suicides were few (n=440), with a May IRR of 2.077 (95% CI 1.267–3.406). School-related suicides at ages 20–29 were non-significant (IRR=1.132, 95% CI 0.908–1.413; P=0.270). Health-related (IRR=1.178; P=0.035) and economic (IRR=1.209; P=0.034) causes were non-significant after BH correction for six comparisons, but became significant when a step from 2022 was included (BH-adjusted P=0.025 and 0.028).

**May ranking:** May was ranked #1 among all months in 2009–2014 and #2 (after March) in 2015–2019 and 2020–2024. In single years, May was among the top two months in 9 of 16.

---

## Discussion

### Principal Findings

This study used 16 years of national suicide statistics (377,688 deaths) to examine gogatsubyo—the Japanese cultural belief that new students and employees experience disproportionate psychological maladjustment in May. May suicides were significantly elevated relative to December (IRR=1.282). On the three predictions derived from gogatsubyo, the evidence was mixed.

First, no difference between May and March was detected in all ages (IRR=0.993, 95% CI 0.919–1.074), so we found no peak specific to May. This does not show that the two months belong to one spring peak: the comparison differed by age. May was higher than March under age 20 and at 80 and over; at 70–79 May had the highest rate of all months (Table 1), although it did not differ significantly from March after BH correction. Second, for all causes combined, we found no evidence that people aged 20–29 are disproportionately affected: their estimate was the lowest (IRR=1.237), although not detectably different from that of the other ages combined, and the differences among the age groups came mainly from ages 70–79. However, about 96% of university entrants were younger than 20 in 2022 [15], and the <20 group had the second-highest May IRR (1.374). This cannot be attributed to new students: the group also includes school pupils, its rates in April and September were higher than in May, and the highest May IRR was at ages 70–79. Third, the results by cause were divided. Work-related suicides were elevated in May as predicted, including among 20–29-year-olds (IRR=1.513) and, in small numbers, under age 20 (IRR=2.077), but suicides with economic, health-related and family-related causes were elevated too, and the rise among 20–29-year-olds was not detectably above March (IRR=1.075, 95% CI 0.922–1.254). School-related suicides showed no clear increase over December (IRR=1.155; P=0.117), a result that depended on the model, and were less frequent in May than in March (IRR=0.748). Taken together, these data neither confirm nor refute the gogatsubyo narrative.

### The Spring Peak: An International Phenomenon

The spring peak in suicide is highly replicated [9], although its timing varies; in the nineteenth-century European data compiled by Durkheim, the maximum fell in summer, most often in June [8]. Proposed explanations include biological factors (effects of weather and light on serotonin) and social factors: intense social and occupational activity in spring, the stress of a season of renewal, and disappointment after excessive expectations of a new start (the "broken promise effect") [4]. Yu et al. (2020) found spring peaks in April–May in most Northern Hemisphere countries and a second, autumn peak in Japan [4]; in our data, March and May had the highest rates.

The gogatsubyo narrative offers a culture-specific causal explanation—April transition stress—for a month that also falls within an international seasonal pattern. The two are not mutually exclusive: the stress of new beginnings is itself one of the explanations proposed for the spring peak [4]. Our data cannot separate them.

### Work-Related Suicides

The elevated work-related suicide rate in May (IRR=1.334 overall; IRR=1.513 among 20–29-year-olds) is consistent with the gogatsubyo concept, although suicides with other causes rose as well. Relative to suicides with an identified cause, work-related suicides were not detectably more frequent in May than in December in all ages (IRR=1.052) but were at ages 20–29 (IRR=1.244). The rise may reflect occupational stress as the initial orientation period ends and new employees face full workload demands. The estimate of the rise was larger at ages 20–29 than at 30 and over, although not significantly so in every model. However, no difference from March was detected, either in all ages (IRR=0.963, 95% CI 0.829–1.119) or among 20–29-year-olds, so the rise cannot be said to be specific to May.

### Comparison with Prior Literature

Okumura et al. (2019) found that psychiatric admissions peaked in July [6]; the authors regarded this as preliminary, and admissions and suicides need not share a seasonal pattern. Matsubayashi et al. (2016) found that suicides of middle and high school students increased sharply around the dates when school sessions began in April and September, with no such pattern at ages 18–26 [5]. That study counted all suicides at those ages, not school-related suicides. In our data, suicide rates under age 20 were low in March and highest in September and April, a pattern that differs from the spring peak in all ages.

### Gogatsubyo and Confirmation Bias

One possible explanation for the persistence of the gogatsubyo belief, which this study did not test, is confirmation bias [10]: a real spring rise in suicides, a culturally salient April transition, and selective media attention could together create the perception of a May-specific crisis among young adults. People who feel unwell in May have a readily available cultural explanation ("it must be gogatsubyo"), which may reinforce the belief regardless of whether May is actually worse than other spring months. The high self-report rates in non-academic surveys [2, 3] could partly reflect such attribution, but we have no data on it.

Similar questions arise for other beliefs about timing and health. The "Monday effect" on cardiovascular events persists as a replicated finding, yet its mechanism remains debated—with explanations ranging from work stress to weekend behavioral changes—illustrating how a culturally intuitive explanation can oversimplify a complex pattern [11]. Similarly, the belief in a full-moon effect on psychiatric admissions persists despite a lack of consistent supporting evidence in modern studies [12].

### Strengths and Limitations

This study has several strengths. First, it uses a national dataset spanning 16 years and 377,688 suicides, providing high statistical power. Second, the negative binomial regression framework appropriately handles overdispersed count data with population offset. Third, it examines the gogatsubyo hypothesis from several angles—overall, age-stratified, cause-stratified, and temporally stratified. Fourth, the difference between May and December was consistent across COVID exclusion, era comparison, and HAC standard errors.

Several limitations should be noted. First, this is an ecological study using suicide as the outcome, which is the most extreme manifestation of psychological distress. Gogatsubyo, as popularly conceived, encompasses milder symptoms (fatigue, loss of motivation, anxiety) that may not be captured by suicide statistics. Individual-level data on psychiatric consultations, sick leave, or employee assistance program utilization would provide a more sensitive test, but such individual-level data are not publicly available in Japan. We also did not measure whether confirmation bias plays any role in the belief. Second, the data do not identify new students or new employees; we used ages 20–29 as a proxy, but most university entrants are younger, and the <20 group in turn includes school pupils. Another table of the source counts students and working people by month and age; we do not report these counts, because both groups change in size every April. Third, the data are monthly aggregates; daily data would enable testing of specific hypotheses about Golden Week (late April–early May national holidays) and the post-holiday return to work/school. We also treated all months as equally long; with person-days as the exposure, February was also significantly higher than December (IRR=1.171; P<0.001) and the difference between April and March shrank (IRR=0.971). Fourth, December was chosen as the reference month because its rate was the lowest in the same data, which makes it easier to find elevated months; allowing for this choice (studentized range), 9 rather than 10 of the 11 months were significantly higher than December. December is also undercounted from 2018, as described above. Fifth, the cause-of-death categories are assigned by police investigation rather than clinical assessment and may not accurately reflect the underlying psychosocial stressors; work-related and school-related causes may be particularly subject to underreporting. Causes were unknown in about a quarter of suicides, and because of the 2022 change in recording, cause-specific counts before and after it cannot be simply compared; as reported above, the significance of several cause-specific results depended on how this was modeled. Sixth, we do not report results by region or by sex, although tables by prefecture, municipality and sex are published. Urban-rural differences in gogatsubyo recognition and in suicide seasonality may exist. Seventh, we did not adjust for environmental confounders such as temperature or photoperiod, which are hypothesized to contribute to the spring suicide peak through serotonergic mechanisms; our study design was not intended to explain the spring peak but rather to test whether May is distinguishable from it.

### Public Health Implications

Our findings do not show a rise in suicides confined to May or to young adults, so they give no reason to limit suicide prevention to May. The months of high risk also differ by age: in all ages rates were highest in March and May, under age 20 they were highest in September and April, at 70–79 in May, and at 80+ they were high from May through September, with the highest rate in July (Table 1). The May rise in work-related suicides among 20–29-year-olds suggests that young workers deserve attention in spring.

More broadly, culturally accepted health beliefs can be examined with public data, but the answer here is incomplete. Because our analysis is limited to population-level suicide data—the most extreme manifestation of psychological distress—we cannot rule out the existence of milder, subclinical forms of May-specific maladjustment that may not manifest in suicide statistics. Individual-level studies using psychiatric consultation records, employee sick leave data, or ecological momentary assessment would be needed to fully evaluate the gogatsubyo phenomenon across the severity spectrum.

---

## References

[1] Kato TA, Kanba S. Modern-type depression as an "adjustment" disorder in Japan: the intersection of collectivistic society encountering an individualistic performance-based system. Am J Psychiatry. 2017;174(11):1051–1053. doi:10.1176/appi.ajp.2017.17010059

[2] Aistat Inc. Survey on gogatsubyo (May sickness) [Internet]. Tokyo: Aistat; 2022 [cited 2026 Mar 23]. Available from: https://istat.jp/archives/4617

[3] MS-Japan Corp. Survey on May sickness among administrative staff and licensed professionals (管理部門・士業の「5月病」実態調査) [Internet]. Tokyo: MS-Japan; 2024 [cited 2026 Mar 23]. Available from: https://company.jmsc.co.jp/info/2024/0531_11963.html

[4] Yu J, Yang D, Kim Y, Hashizume M, Gasparrini A, Armstrong B, et al. Seasonality of suicide: a multi-country multi-community observational study. Epidemiol Psychiatr Sci. 2020;29:e163. doi:10.1017/S2045796020000748

[5] Matsubayashi T, Ueda M, Yoshikawa K. School and seasonality in youth suicide: evidence from Japan. J Epidemiol Community Health. 2016;70(11):1122–1127. doi:10.1136/jech-2016-207583

[6] Okumura Y, Sugiyama N, Noda T, Tachimori H. Psychiatric admissions and length of stay during fiscal years 2014 and 2015 in Japan: a retrospective cohort study using a nationwide claims database. J Epidemiol. 2019;29(8):288–294. doi:10.2188/jea.JE20180096

[7] Ministry of Health, Labour and Welfare. Basic data on suicide in communities (地域における自殺の基礎資料) [Internet]. Tokyo: MHLW; [cited 2026 Mar 23]. Available from: https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/0000140901.html

[8] Durkheim E. Le suicide: étude de sociologie. Paris: Félix Alcan; 1897.

[9] Woo JM, Okusaga O, Postolache TT. Seasonality of suicidal behavior. Int J Environ Res Public Health. 2012;9(2):531–547. doi:10.3390/ijerph9020531

[10] Nickerson RS. Confirmation bias: a ubiquitous phenomenon in many guises. Rev Gen Psychol. 1998;2(2):175–220. doi:10.1037/1089-2680.2.2.175

[11] Barnett AG, Dobson AJ. Excess in cardiovascular events on Mondays: a meta-analysis and prospective study. J Epidemiol Community Health. 2005;59(2):109–114. doi:10.1136/jech.2003.019489

[12] Raison CL, Klein HM, Steckler M. The moon and madness reconsidered. J Affect Disord. 1999;53(1):99–106. doi:10.1016/S0165-0327(99)00016-6

[13] Furusho S. A survey on "May syndrome" and social support network of nursing university students (看護系大学生の「5月病」とsocial support networkの実態について). Journal of Japan Academy of Psychiatric and Mental Health Nursing. 1992;1(1):9–18. doi:10.20719/japmhn.KJ00006916532 [abstract]

[14] Suzuki K, Endo A, Akutsu T, Hoshi H, Suekane A, Yamamoto R, et al. Seasonal and cultural effects on calendar day variations in trauma incidence in Japan. Sci Rep. 2025;15:44106. doi:10.1038/s41598-025-27973-z

[15] Ministry of Education, Culture, Sports, Science and Technology. School Basic Survey, fiscal year 2022: university entrants by age (学校基本調査 年齢別入学者数) [Internet]. Tokyo: MEXT; [cited 2026 Dec 10]. Available from: https://www.e-stat.go.jp/stat-search/file-download?statInfId=000032265031&fileKind=0

---

## Acknowledgments

The original version was drafted by Claude (Anthropic, Claude Opus 4.6) under the author's direction; Claude also processed the data, wrote the statistical code, and reviewed the literature. Before posting, it was reviewed three times by Claude models and once by a GPT model (OpenAI); the qualification of its conclusions about the limits of suicide data was added in response to the GPT review. This corrected version started from a reproducibility audit of the original by an OpenAI agent and was prepared with Claude (Anthropic, Claude Opus 5.5), used through Claude Code: under the author's direction, Claude checked the original version, wrote and ran the added analyses, and drafted the corrections. Drafts of this version were reviewed by Claude and by OpenAI's GPT models. The interpretations and final editorial decisions of the original version were made by the human author; in this version, the author decided the revised conclusions and title. Academic references with DOIs were verified against PubMed, CrossRef or J-STAGE; web-based sources were verified by direct URL access. Any errors remain the responsibility of the author.

## Author Contributions (CRediT)

**Mizuki Shirai:** Conceptualization, Methodology, Supervision, Project Administration, Writing – Review & Editing. The software, the analysis, the figures and the first drafts were produced by Claude under the author's direction (see Acknowledgments).

## Conflict of Interest

The author declares no conflicts of interest per ICMJE guidelines.

## Funding

This research received no external funding.

## Data Availability

Suicide statistics are publicly available from the Japanese Ministry of Health, Labour and Welfare [7]. Population estimates are publicly available from the Statistics Bureau of Japan (https://www.e-stat.go.jp/). Analysis code is available at https://github.com/rehabilitation-collaboration/gogatsubyo.

## Figure Legends

**Figure 1.** Monthly suicide rate pattern in Japan (2009–2024). Mean monthly suicide rate per 100,000 person-years across 16 years. Error bars represent standard deviations. May (20.5) is the second-highest month after March (20.6). December (16.0) is the reference month in regression analyses.

**Figure 2.** Forest plot of May incidence rate ratios (IRR) by subgroup. IRRs are from negative binomial regression with December as reference. Red indicates statistical significance after Benjamini-Hochberg correction; blue indicates non-significance. Upper panel: age groups; lower panel: cause of death categories (suicides with an identified cause). School-related and relationship-related suicides are non-significant.

**Figure 3.** May incidence rate ratios (reference: December) with 95% confidence intervals in three eras (2009–2014, 2015–2019, 2020–2024). December counts from 2018 are incomplete, so the later two values are somewhat too high (see Sensitivity Analyses).

## Tables

**Table 1.** Descriptive statistics of monthly suicide counts by age group in Japan (2009–2024). Values are mean (SD) of monthly counts and rates per 100,000 person-years across 16 years.

**Table 2.** Monthly incidence rate ratios (IRR) from negative binomial regression (reference: December). All ages, 2009–2024. BH = Benjamini-Hochberg corrected significance. The last column gives the IRR of a Poisson model with a 95% CI from Newey-West heteroscedasticity- and autocorrelation-consistent (HAC) standard errors.

**Table 3.** May incidence rate ratios by age group and cause of death. Upper panel: age-stratified analysis. Lower panel: cause-stratified analysis. BH = Benjamini-Hochberg corrected significance.

**Table 4.** Sensitivity analyses for May IRR. COVID exclusion, era comparison, and cause-specific analysis within the 20–29 age group.
