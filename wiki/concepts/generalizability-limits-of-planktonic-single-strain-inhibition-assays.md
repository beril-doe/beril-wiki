---
type: "Concept"
description: "Caveats on assay design, cohort selection, biofilm relevance and omitted nutrients that bound inference from laboratory inhibition data."
sources: ["summaries/amr_cofitness_networks__REPORT.md", "summaries/amr_fitness_cost__REPORT.md", "summaries/cf_formulation_design__REPORT.md", "summaries/field_vs_lab_fitness__REPORT.md", "summaries/fitness_effects_conservation__REPORT.md", "summaries/fw300_metabolic_consistency__REPORT.md", "summaries/genotype_to_phenotype_enigma__REPORT.md", "summaries/ibd_phage_targeting__REPORT.md", "summaries/pitfalls.md"]
---
# Generalizability limits of planktonic single-strain inhibition assays

This page covers caveats on assay design, cohort selection, biofilm relevance and omitted nutrients that bound inference from laboratory inhibition data. Most of the evidence comes from the cf_formulation_design project, whose PA14 inhibition assays tested a minority (<5%) CF Pseudomonas aeruginosa variant. [src: cf_formulation_design] The evidence is mostly the authors' stated caveats, not measured sizes of each bias. See [[entities/pseudomonas-aeruginosa-pa14]] and [[concepts/pseudomonas-aeruginosa-strain-diversity-and-representativeness-of-reference-strains]].

## Literature Context

Two candidate papers address the gap this page identifies, which is that planktonic susceptibility or inhibition data may not predict behaviour in the cystic fibrosis (CF) lung. A review of susceptibility testing in biofilm-growing bacteria links the lack of correlation between conventional susceptibility results and therapeutic success in chronic infections to the use of planktonic rather than biofilm-growing bacteria. It uses chronic *Pseudomonas aeruginosa* infection in CF as its leading example [PMID 24766583](https://pubmed.ncbi.nlm.nih.gov/24766583/). The review also reports that several studies found very significant quantitative and qualitative differences in antibiotic effects on planktonic versus biofilm bacteria. It notes that standardization of procedures, parameters and breakpoints is still needed before such tests reach routine clinical use. This is an abstract-level review, not a direct test of the formulation approach in the hub.

An experimental study built an artificial sputum medium (ASM) microtitre assay containing amino acids, mucin and free DNA. It tested tobramycin against 15 *P. aeruginosa* isolates [PMID 22711026](https://pubmed.ncbi.nlm.nih.gov/22711026/). Compared with standard broth growth, there was some evidence of increased MIC values in ASM. The largest differences appeared under microaerophilic conditions, with resistance up to >128 fold higher than in aerobic assays. The authors also criticize existing methods for relying on single or a few isolates grown aerobically and planktonically. This study used an antibiotic, not competing commensals, and it was in vitro.

A third paper is related but does not address the planktonic-versus-clinical testing gap. It combined flow-cell biofilms grown in an artificial CF sputum medium with a 2D mathematical model to examine inhaled silver carbene complex (SCC) treatment of *P. aeruginosa* biofilms [PMID 23518337](https://pubmed.ncbi.nlm.nih.gov/23518337/). In the simulations, environmental inactivation of SCC was critical for aqueous SCC but not for SCC-polymer treatment. Polymer particle degradation rate was an important parameter that could be chosen optimally given environmental conditions and bacterial susceptibility. It is an in vitro and in silico study. It shows that a CF-like biofilm model can be built, but it says nothing about single-strain inhibition assays.

The corpus's caveats are consistent with this literature. The hub says planktonic PA14 inhibition may not translate to biofilm disruption in the structured CF lung. Its proposed CFBE biofilm challenge, with PA14 CFU and biomass measured over 48 hours, matches the field's move toward biofilm and sputum-like models [PMID 24766583](https://pubmed.ncbi.nlm.nih.gov/24766583/). The hub's concern about omitted nutrients such as mucins is also in line with ASM work, which includes mucin and DNA [PMID 22711026](https://pubmed.ncbi.nlm.nih.gov/22711026/). The candidates do not cover the hub's other limits: PA14 as a minority ExoU+ strain, GC-confounded codon usage bias, and cohort enrichment in the 142-isolate core. Those points are specific to this corpus and remain untested against the literature here. The candidates concern antibiotics, not commensal-based formulations, so the corpus's extension of the planktonic-assay concern to inhibition by competing organisms is an extrapolation, not an established finding.

## Reference strain representativeness

The inhibition assays rest on one reference strain that is atypical of cystic fibrosis (CF) infection. All inhibition assays used PA14, which is ExoU+ and Pel-only and represents <5% of CF P. aeruginosa isolates. Type III secretion system (T3SS) typing of 6,760 P. aeruginosa genomes found CF isolates are 94% ExoS+ while PA14 is ExoU+. The report says its pangenome analysis confirms amino acid catabolism is identical across ExoU+ and ExoS+ strains. It adds that the inhibition measurements themselves have not been validated against ExoS+/PAO1-type strains. For that reason it elevated Proposed Experiment 4.6, which extends testing to PAO1 and clinical strains, because confirming inhibition against ExoS+ strains is essential. [src: cf_formulation_design] The central pitfalls digest records the same limit: PA14 assays test the formulation against a minority variant. [src: pitfalls] Clinical isolates, especially mucoid variants adapted to chronic infection, may respond differently to competitive exclusion. [src: cf_formulation_design]

## Planktonic versus biofilm growth

The assays measure planktonic competition, but PA14 in CF lungs grows mainly in biofilms. Metabolic dynamics, diffusion gradients and spatial structure differ substantially there. The report therefore says planktonic inhibition may not translate to biofilm disruption in the structured CF lung. It proposes establishing PA14 biofilms on CF bronchial epithelial cell cultures (CFBE), challenging them with formulation organisms, and measuring PA14 CFU and biofilm biomass over 48 hours. [src: cf_formulation_design] See also [[entities/cystic-fibrosis-sputum]].

## Omitted nutrients and readout

The tested conditions cover only part of the CF lung chemistry. The report tested 22 carbon sources covering major amino acids and glucose/lactate. It omitted mucins, lipids, iron, polyamines and the sugar alcohols its genomic analysis predicts as important. CF lung nutrients extend beyond amino acids, and iron limitation and acidic pH may reveal additional competitive advantages or vulnerabilities. The proposed follow-up tests the 5 core species on N-acetylglucosamine, putrescine/spermidine, iron-limited conditions and pH 6.5 (CF sputum pH). Endpoint optical density (OD) shows whether an organism can grow on a substrate, not how fast. [src: cf_formulation_design]

## Cohort selection

The core cohort is a selected subset. It overlaps inhibition and carbon utilization data in 142 isolates, which limits multivariate model power, and growth kinetics exist for only 32 isolates. It covers 62 of 211 species (29%). It is enriched for species with multiple assay types and may over-represent organisms prioritized for deeper characterization. The enrichment reflects deliberate selection of inhibition-tested species. [src: cf_formulation_design] Genus shares in the core cohort versus the full collection are in the table.

| Genus | Core cohort | Full collection |
|---|---|---|
| Rothia | 22% | 6% [src: cf_formulation_design] |
| Streptococcus | 15% | 8% [src: cf_formulation_design] |
| Neisseria | 8% | 3% [src: cf_formulation_design] |
| Gemella | 7% | 3% [src: cf_formulation_design] |

The underlying PROTECT isolate collection reflects the typical CF airway microbiome plus deliberate oversampling of pathogens. The report expects the metabolic overlap–inhibition relationship to generalize, but absolute R² may differ for under-represented taxa. [src: cf_formulation_design]

## Genomic proxies for growth

Genome-based proxies did not substitute for laboratory growth data. The P. aeruginosa genome (6.58 Mb, 6,177 CDS) is 2.5–3× larger than the commensal genomes (2.1–2.7 Mb, 2,200–3,000 CDS). Codon usage bias analysis of ribosomal proteins showed variation across species. Cross-species comparisons were confounded by GC content, which ranged from 31% for Gemella sanguinis to 73% for Micrococcus luteus. Extreme GC composition inflated scores regardless of growth optimization. The report concludes that the analysis cannot reliably distinguish growth rate differences and that lab growth data remain the definitive measure on amino acid substrates. [src: cf_formulation_design] See [[entities/codon-usage-bias]].

## Laboratory conditions beyond the CF project

Other reports show related limits on inference from laboratory data.

- Cofitness enrichment among antimicrobial resistance (AMR) genes may reflect shared dispensability under laboratory conditions rather than genuine co-regulation. [src: amr_cofitness_networks] The report generalizes this to any cofitness study of lab-grown organisms. [src: amr_cofitness_networks] See [[concepts/shared-dispensability-as-a-confound-in-cofitness-enrichment]].
- The amr_fitness_cost report interprets AMR-gene loss as a small competitive advantage that matters over evolutionary timescales but is invisible in short-term growth assays. [src: amr_fitness_cost]
- Novel singleton genes show near-zero mean fitness, suggesting they are largely invisible to lab fitness assays. [src: fitness_effects_conservation]
- A gene predictive of growth across genera may show no fitness defect when disrupted in one strain, because of redundant pathways or differences between lab condition and growth assay. [src: genotype_to_phenotype_enigma]
- The Desulfovibrio vulgaris Hildenborough study's single-organism scope limits generalizability, especially to organisms with larger accessory genomes. [src: field_vs_lab_fitness]
- A single-strain BacDive glycine measurement is insufficient to draw conclusions in the FW300-N2E3 comparison. [src: fw300_metabolic_consistency]
- The IBD phage report has a structural single-cohort caveat with no project-internal replication path. [src: ibd_phage_targeting] It treats literature curation, experimental host-range data and in-vivo phageome observation as necessary but individually insufficient for phage cocktail design. [src: ibd_phage_targeting]

## Open Directions

- Run the inhibition assays against PAO1 and ExoS+ clinical isolates, including mucoid variants, to test whether PA14 results hold for the 94% ExoS+ majority.
- Compare PA14 biofilm challenge on CFBE cultures with planktonic inhibition for the same formulation organisms, to measure how far the planktonic ranking carries over.
- Repeat competition on the expanded substrate panel (N-acetylglucosamine, polyamines, iron limitation, pH 6.5) to see whether rankings change.
- Extend growth kinetics beyond 32 isolates and reweight the 142-isolate cohort by the full-collection genus shares, to see whether R² shifts for under-represented taxa.
- Test cofitness enrichment against a dispensability-matched control gene set, to separate shared dispensability from co-regulation.
