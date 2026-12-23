# Suicides in May in Japan, 2009 to 2024: a comparison with neighbouring months in relation to gogatsubyo ("May sickness")

Mizuki Shirai, MHS

Specified Nonprofit Corporation Rehabilitation Collaboration, Suita, Osaka, Japan

Corresponding author: Mizuki Shirai, rehabilitation.collaboration@gmail.com. ORCID: 0009-0005-3615-0670

## Correction Notice

Date of this notice: {{notice_date|s}}.

This is a corrected and rewritten version of the paper first posted on SSRN on 20 July 2026 (abstract 7112321). The first version concluded that suicide data do not support gogatsubyo, which went beyond its results. A corrected version of 11 December 2026 withdrew that conclusion. The present version replaces both with one comparison: May against neighbouring months of the same year. It no longer uses December as the reference, because December counts are incomplete from 2018. It drops the models, tests and explanations that this comparison does not need. Earlier versions are kept in the repository under the tags v1.0-as-posted and v2.0-corrected, and CORRECTIONS.md there lists the corrected items.

End of Notice.

## Abstract

Background: Gogatsubyo ("May sickness") is a Japanese term for low mood and loss of motivation in new students and employees some weeks after the April start of the school and business year. We examined whether suicides rise in May beyond the neighbouring months.

Methods: We used national police-based counts of {{suicides|n}} suicides by month from 2009 to 2024. Daily numbers in May were compared with those in April and June, and with those in March, of the same years, by conditional Poisson regression with standard errors clustered by year.

Results: Suicides per day in May were {{all_ages.april_june.ratio|r2}} times those in April and June (95% CI {{all_ages.april_june.ci.0|r2}} to {{all_ages.april_june.ci.1|r2}}) and {{all_ages.march.ratio|r2}} times those in March ({{all_ages.march.ci.0|r2}} to {{all_ages.march.ci.1|r2}}). Against April and June, the ratio was {{ages.under_20.april_june.ratio|r2}} ({{ages.under_20.april_june.ci.0|r2}} to {{ages.under_20.april_june.ci.1|r2}}) under age 20 and {{ages.20_29.april_june.ratio|r2}} ({{ages.20_29.april_june.ci.0|r2}} to {{ages.20_29.april_june.ci.1|r2}}) at ages 20 to 29. For suicides linked to work problems at ages 20 to 29 it was {{reasons.work_20_29.april_june.ratio|r2}} ({{reasons.work_20_29.april_june.ci.0|r2}} to {{reasons.work_20_29.april_june.ci.1|r2}}).

Conclusions: Suicides in Japan were frequent in May, but not clearly more so than in the months around it, and not at the ages of most new students and employees. The data do not identify new students or employees, and suicide counts say nothing about milder distress.

Keywords: gogatsubyo; May sickness; suicide; seasonality; Japan.

## Introduction

In Japan the school and business year starts in April. Gogatsubyo, literally "May sickness", is a popular name for low mood and loss of motivation in new students and employees some weeks later. In a survey by a private company, 53% of 300 working members of an online panel said they had experienced it [1]. A study of nursing students measured it with a questionnaire in June and September [2].

Suicides are most frequent in spring in many countries, including Japan [3]. A high number in May is therefore not by itself a sign of gogatsubyo. Among people aged 6 to 26 in Japan, suicides of school-age children rose sharply when school terms began in April and September, a pattern not seen at ages 18 to 26 [4].

We ask whether suicides in May exceed those in the neighbouring months of the same year, in all ages, in young people, and among suicides linked to work or school problems.

## Methods

### Data

The Ministry of Health, Labour and Welfare publishes monthly numbers of suicides based on police records [5]. We used the national table by date of suicide for January 2009 to December 2024 ({{months|n}} months). It gives numbers by age group and by the problems that the police linked to the suicide. The tables were provisional until 2017 and final from 2018. More than one problem can be recorded for one person, and none was identified for {{unknown_reason|n}} suicides ({{unknown_share|pct0}}%). The rules for recording problems changed in 2022. The report follows the STROBE statement where it applies [6].

### Comparison

We divided the number of suicides by the number of days in the month. May was compared with April and June together, the months before and after it, and with March, the month with the highest number. The ratio was estimated by Poisson regression conditional on the total of each year, so that only months of the same year are compared. Changes between years, in numbers or in recording, therefore do not enter the ratio. Standard errors were clustered by year, and 95% confidence intervals used the t distribution with 15 degrees of freedom.

The same comparison was made under age 20, at ages 20 to 29 and at 30 or older. It was also made for suicides linked to work problems (all ages and 20 to 29) and to school problems (all ages, under 20, and 20 to 29). Two sensitivity analyses left out 2020 to 2023, the years of the COVID-19 pandemic, and used suicides in the Vital Statistics for 2015 to 2024 [7]. The intervals are not adjusted for the number of comparisons.

### Changes from earlier versions

The analyses were not registered. They were fixed in writing before they were run, but after the results of the earlier versions were known. Those included the comparison of May with March. The comparison with April and June had not been made before, although the monthly rates had been published. The earlier versions also gave ratios for six kinds of problems and eight age groups with December as the reference. They are not repeated here.

## Results

There were {{all_ages.march.case|n}} suicides in May, {{per_day.5|f1}} per day, against {{per_day.3|f1}} in March, {{per_day.4|f1}} in April and {{per_day.6|f1}} in June (Figure 1). March and May had the highest daily numbers and December the lowest.

In all ages the ratio of May to April and June was {{all_ages.april_june.ratio|r2}} (95% CI {{all_ages.april_june.ci.0|r3}} to {{all_ages.april_june.ci.1|r3}}). May was above these two months in {{may_above_april_june_years|n}} of 16 years. The ratio to March was {{all_ages.march.ratio|r2}} ({{all_ages.march.ci.0|r2}} to {{all_ages.march.ci.1|r2}}).

Neither young group had more suicides in May than in April and June (Table 1). Under age 20, May exceeded March (ratio {{ages.under_20.march.ratio|r2}}), but the daily numbers were highest in September and April (Figure 1). At age 30 or older the ratio to April and June was {{ages.30_over.april_june.ratio|r2}} ({{ages.30_over.april_june.ci.0|r2}} to {{ages.30_over.april_june.ci.1|r2}}).

Suicides linked to work problems were not clearly more frequent in May. At ages 20 to 29 the interval was wide and included an increase of up to {{work_young_upper|n}}% over April and June. Suicides linked to school problems were less frequent in May than in April and June.

The ratio of May to April and June was {{without_2020_2023.april_june.ratio|r2}} ({{without_2020_2023.april_june.ci.0|r2}} to {{without_2020_2023.april_june.ci.1|r2}}) without 2020 to 2023 and {{vital_statistics.april_june.ratio|r2}} ({{vital_statistics.april_june.ci.0|r2}} to {{vital_statistics.april_june.ci.1|r2}}) in the Vital Statistics.

## Discussion

May was among the months with the most suicides, but it did not stand out clearly from the months around it. The small difference in all ages came mainly from people aged 30 or older, who are not the group that gogatsubyo describes.

This does not show that gogatsubyo does not exist. The term describes low mood and loss of motivation, which suicide counts do not measure. It is said to affect new students and employees, whom these data do not identify. An increase limited to them could be hidden among all people of the same age.

For work problems at ages 20 to 29, the data allow no conclusion. An increase in May is possible, and so is no difference.

This study has four main limitations. First, monthly numbers cannot show changes within a month, for example after the holidays of early May. If distress lasts from May into June, a comparison with June makes the difference smaller. Second, the problems linked to a suicide are judged by the police and are missing for about a quarter. Third, there were only 16 years, so small differences cannot be excluded. Fourth, weather and other seasonal influences were not separated.

## Declarations

**Research conduct and use of AI:** Claude (Anthropic) wrote the code, ran the analyses and drafted the text of all versions under the direction of the author, who chose the topic and approved the work. The first version was prepared with Claude Opus 4.6 and the version of 11 December 2026 with Claude Opus 5.5, after an audit by an OpenAI agent. This version was prepared with Claude Opus 5.6. All versions were revised after comments from Claude and GPT models. None was peer reviewed. The author takes responsibility for the content.

**Ethics:** This study used only published numbers of suicides. No individual-level data were accessed. Under the Japanese Ethical Guidelines for Medical and Biological Research Involving Human Subjects (2021; partially amended in 2022, 2023 and 2026), research using only existing information that is not information relating to an individual is not subject to the Guidelines (Chapter 1, Part 3, 1.C(ii)) [8]. No ethics committee review was therefore sought. The study was conducted in accordance with the principles of the Declaration of Helsinki where applicable.

**Author contributions (CRediT):** Mizuki Shirai: Conceptualization, Methodology, Writing - review and editing.

**Conflict of interest:** The author declares no conflicts of interest per ICMJE guidelines.

**Funding:** This research received no external funding.

**Data and code availability:** The monthly numbers, code and results of this version are in https://github.com/rehabilitation-collaboration/gogatsubyo (folders data and v3).

## References

1. Aistat Inc. Survey on gogatsubyo (in Japanese). 2022. https://istat.jp/archives/4617. Accessed 23 March 2026.
2. Furusho S. A survey on "May syndrome" and social support network of nursing university students (in Japanese). Journal of Japan Academy of Psychiatric and Mental Health Nursing. 1992;1(1):9-18. doi:10.20719/japmhn.KJ00006916532
3. Yu J, Yang D, Kim Y, Hashizume M, Gasparrini A, Armstrong B, et al. Seasonality of suicide: a multi-country multi-community observational study. Epidemiol Psychiatr Sci. 2020;29:e163. doi:10.1017/S2045796020000748
4. Matsubayashi T, Ueda M, Yoshikawa K. School and seasonality in youth suicide: evidence from Japan. J Epidemiol Community Health. 2016;70(11):1122-1127. doi:10.1136/jech-2016-207583
5. Ministry of Health, Labour and Welfare. Basic data on suicide in communities (in Japanese). https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/0000140901.html. Accessed 23 March 2026.
6. von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. Lancet. 2007;370(9596):1453-1457. doi:10.1016/S0140-6736(07)61602-X
7. Ministry of Health, Labour and Welfare. Vital Statistics of Japan: deaths by month, sex and cause (in Japanese). https://www.e-stat.go.jp/. Files for 2015 to 2024.
8. Ministry of Education, Culture, Sports, Science and Technology; Ministry of Health, Labour and Welfare; Ministry of Economy, Trade and Industry. Ethical Guidelines for Medical and Biological Research Involving Human Subjects. 23 March 2021, partially amended on 10 March 2022, 27 March 2023 and 27 August 2026 (in Japanese). https://www.mhlw.go.jp/content/001743409.pdf

## Tables and figures

**Table 1.** Suicides per day in May relative to other months of the same years. Persons of unknown age are counted only in all ages. CI, confidence interval.

[[Table 1: ../results/table1.md]]

**Figure 1.** Suicides per day by month, 2009 to 2024. May is marked. The vertical scales differ.

[[Figure 1: ../results/figure1.png]]
