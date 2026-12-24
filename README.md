<img width="100%" src="assets/header.svg" alt="Mohamed Mostafa — animated DNA helix"/>

<div align="center">

[![Typing SVG](https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=19&duration=2600&pause=900&color=8B5CF6&center=true&vCenter=true&width=760&lines=Genomes+meet+hospitals+here;Variant+pipelines+%E2%86%92+FHIR+reports;Encounters+%E2%86%92+calibrated+risk;Admissions+%E2%86%92+capacity+decisions;Every+number+reproducible)](https://git.io/typing-svg)

**Health Informatics | Bioinformatics | Biomedical Data Science**

[![Portfolio](https://img.shields.io/badge/Portfolio-Visit-5e17eb?style=for-the-badge&logo=googlechrome&logoColor=white)](https://echopi207.github.io/biomedical-informatics-portfolio/)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/mohamed-mostafa-mohamed)
[![Email](https://img.shields.io/badge/Email-Contact-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:Mohamed.Mostafa.req@gmail.com)
[![Paper](https://img.shields.io/badge/Paper-BioTechnologia_2025-2dd4bf?style=for-the-badge&logo=googlescholar&logoColor=white)](https://doi.org/10.5114/bta/202470)
[![Knowledge Hub](https://img.shields.io/badge/Knowledge_Hub-Notion-ffffff?style=for-the-badge&logo=notion&logoColor=black)](https://buttercup-saver-245.notion.site/Mohamed-Mostafa-ECHO-s-Space-bcc478a7e11543c99303f650f0767004)

</div>

---

## 🧬 Portfolio — 13 executed projects

**[echopi207.github.io/biomedical-informatics-portfolio](https://echopi207.github.io/biomedical-informatics-portfolio/)** — every number reproducible; assumptions labelled, null findings reported.

Pathway profiles: [Health Informatics](https://echopi207.github.io/biomedical-informatics-portfolio/health-informatics.html) · [Bioinformatics](https://echopi207.github.io/biomedical-informatics-portfolio/bioinformatics.html)

| Project | Headline result | Code |
|---|---|---|
| **Hospital KPI Dashboard** | Working 3-page dashboard on a Synthea population, every KPI defined in writing before it is charted; ED 154.8/1,000 pt-yrs; the top 5 patients hold 50.9% of readmissions, which is 5 of the 18 patients readmitted at all | [repo](https://github.com/ECHOPI207/hospital-kpi-dashboard) |
| **Diabetes Readmission Analytics** | 99,340 encounters; each prior stay OR 1.31; transfers OR 2.67; two-field follow-up list | [repo](https://github.com/ECHOPI207/readmission-prediction-audit) |
| **Readmission Prediction & Audit** | Patient-level split; gradient boosting AUROC 0.669, ECE 0.0055; top-20% captures 38%; fairness-audited. Holds the association analysis above as well, so both run from one command | [repo](https://github.com/ECHOPI207/readmission-prediction-audit) |
| **Clinical Database & SQL Analytics** | 53,346 Synthea encounters · 299,255 coded observations (268,891 LOINC); SQL and Python implementations cross-checked in the same run; 15 queries + index optimization | [repo](https://github.com/ECHOPI207/clinical-database-sql) |
| **FHIR R4 Data Pipeline** | 3,591 resources parsed against the R4B models (96.6% Observations valid); ICU alarms → DetectedIssue bundle, round-trip verified | [repo](https://github.com/ECHOPI207/fhir-r4-data-pipeline) |
| **Operations & Quality Intelligence** | Funnel plots + SPC + queueing simulation, built correctly on a synthetic file whose ten departments are one population and where no patient is admitted twice; +20% demand needs +150 beds under its own distributions | [repo](https://github.com/ECHOPI207/hospital-operations-quality) |
| **Clinical NLP** | 4,966 public transcriptions; de-identification F1 0.968 on injected PHI, closed-world by construction (LOCATION recall 0.884 is the ceiling); RxNorm-validated medication extraction | [repo](https://github.com/ECHOPI207/clinical-nlp-deidentification) |
| **HL7 → FHIR → OMOP Engine** | 773 messages reconciled exactly across three standards; 99.24% concept coverage | [repo](https://github.com/ECHOPI207/hl7-fhir-omop-engine) |
| **Clinical Genomics FHIR Pipeline** | 21 ClinVar variants annotated live by VEP → validated FHIR Genomics bundle → 3 high CDS alerts | [repo](https://github.com/ECHOPI207/clinical-genomics-fhir-pipeline) |
| **TCGA-BRCA Multi-Omics** | 195 tumors + 50 normals (GDC); 6,848 DE genes at baseline, 4,200 after adjusting for tissue source site; survival honestly underpowered | [repo](https://github.com/ECHOPI207/tcga-brca-multiomics) |
| **Reproducible RNA-seq Analysis Pipeline** | Nextflow 21/21 tasks, full-depth ENA yeast data; 11 DE genes under phosphate starvation, 6 of them phosphate genes (PHO84, PHO12, PHO81, VTC1/3/4) | [repo](https://github.com/ECHOPI207/nextflow-rnaseq-yeast) |
| **TBI Biomarker Structural Reanalysis** | Published study reproduced in code: 447 models rescored, 44 claims audited, GFAP burial reframed; ESMFold TM 0.974/0.955/0.481 | [repo](https://github.com/ECHOPI207/tbi-biomarker-structural-reanalysis) |
| **TBI Biomarker Proteomics Panel** | Two PRIDE datasets reanalysed confound-aware: the blood separation tracks extracranial injury, not TBI; in CSF GFAP decays with a half-life of ~2.9 days | [repo](https://github.com/ECHOPI207/tbi-biomarker-proteomics-panel) |

**Also on GitHub:** [StarVac](https://github.com/ECHOPI207/Vacuum-Therapy-PIC) (PIC vacuum-therapy bench prototype) · research in progress: VT-CARE-AP, AMP Discovery via RL


---

## 📄 Publication

Mohamed MM, El-Absawy EA, Ahmed HM, Hasan ME. **Integration of proteomics and bioinformatics in traumatic brain injury biomarker discovery.** *BioTechnologia* 2025;106(2):123–150. [DOI 10.5114/bta/202470](https://doi.org/10.5114/bta/202470) — indexed in PubMed Central.

Structural bioinformatics of GFAP, S100B and UCHL-1: conserved regions, MEGA11 phylogenetics, domains, AlphaFold/I-TASSER modeling, motifs & PTMs. Independently rescored in code, including the published refinement TM-scores of 0.79–0.99, which the evaluation table archived with the data does not reproduce: [tbi-biomarker-structural-reanalysis](https://github.com/ECHOPI207/tbi-biomarker-structural-reanalysis)

---

## 📊 GitHub activity

<div align="center">

<img width="100%" src="assets/stats.svg" alt="Public repos, contributions over the last year, current day streak, executed projects and peer-reviewed papers"/>

</div>

---

## 🛠️ Skills

<div align="center">

[![Skills](https://skillicons.dev/icons?i=python,r,sql,postgres,mysql,git,github,docker,linux,html,css,js,react,ts,firebase,arduino&perline=8)](https://skillicons.dev)

</div>

- **Interoperability** — HL7 v2 · FHIR R4 (incl. Genomics Reporting) · OMOP CDM · LOINC / ICD-10 / RxNorm / SNOMED CT
- **Genomics & structural bioinformatics** — Nextflow · Salmon · DESeq2 · VEP · ClinVar · GDC/TCGA · AlphaFold · MEGA11
- **Clinical ML** — calibrated prediction · fairness auditing · clinical NLP & de-identification
- **Hospital operations** — Power BI + DAX · Streamlit · KPI design · funnel plots · SPC · capacity simulation
- **Data engineering** — SQL modeling · Python pipelines · star schemas · data-quality frameworks

---

## 🛤️ Journey

- **2019** — B.Sc. Medical Sciences, Biomedical Equipment — Excellent with Honors (3.89/4.00), October 6 University
- **2019–2024** — Demonstrator, October 6 University (Medical Informatics, Biostatistics, AI/Python)
- **2024–2025** — Assistant Lecturer, Faculty of CS & AI, Al-Ryada University (RST)
- **2025** — M.Sc. Genetic Engineering & Biotechnology — Bioinformatics (Databases), University of Sadat City; TBI paper published
- **Now** — Second M.Sc. in Biomedical Equipment Technology (Medical Informatics Specialization) (thesis: VT-CARE-AP ICU alarm prioritization with FHIR reporting) + PhD studies; Health Informatics instructor

## 🎓 Certifications

- Medical Informatics & Technology — Al-Azhar University with Linnaeus University (Erasmus+), 2022
- Digital Egypt Pioneers (DEPI) — Data Analytics, 2024–2025
- Data Analytics Programme — ALX, 2025
- HCIA-AI V4.0 — Huawei ICT Academy
- Total Quality Management — Ain Shams University; ISO 9001:2015 & ISO 45001:2018

---

<div align="center">

*Clinical meaning survives every transformation — from HL7 segment to OMOP row to boardroom KPI.*

[Knowledge Hub (Notion)](https://buttercup-saver-245.notion.site/Mohamed-Mostafa-ECHO-s-Space-bcc478a7e11543c99303f650f0767004) · [Telegram](https://t.me/ECHO_PI) · [Facebook](https://www.facebook.com/NetimPI)

<img width="100%" src="assets/footer.svg" alt="Mohamed Mostafa"/>

</div>
