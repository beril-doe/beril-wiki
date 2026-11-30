---
type: "Concept"
description: "How phage-host infection data and pathogen genome annotations bear on whether receptors or defense systems limit infection and what that means for phage therapy; stops at the report's datasets (E. coli panel, four PhageFoundry pathogens)."
sources: ["summaries/berdl_data_atlas__REPORT.md", "summaries/discoveries.md", "summaries/ibd_phage_targeting__REPORT.md", "summaries/phage_defense_arsenal__REPORT.md", "summaries/prophage_ecology__REPORT.md", "summaries/snipe_defense_system__REPORT.md"]
---
# Adsorption receptors versus defense systems as determinants of phage host range

Phage-host infection data from an *E. coli* panel and genome annotations from four PhageFoundry pathogens bear on one question: does the phage's adsorption step (surface receptors) or the host's antiphage defense systems limit infection? The *E. coli* panel favours receptors as the main predictor, and the evidence is one published dataset analysed by one report. The pathogen annotations show where a receptor-targeting defense (SNIPE) co-occurs with its receptor, but they are annotation counts, not infection tests. See [[entities/phagefoundry]] for the host collection (about 1,950 host genomes across 5 host species). [src: berdl_data_atlas]

## Literature Context

The candidate papers largely agree that surface receptors are a first and major determinant of phage host range, with defense systems acting as an additional layer. In 20 Salmonella isolates challenged with 52 wild phages (more than 1,000 interactions), receptor identity and surface phase variation explained about 67% of susceptibility patterns, so cell-surface architecture was the major determinant [PMID 42849435](https://pubmed.ncbi.nlm.nih.gov/42849435/). The same study found a prophage-encoded defense factor, AppA, that blocks phage DNA packaging among resistance phenotypes that surface features did not explain [PMID 42849435](https://pubmed.ncbi.nlm.nih.gov/42849435/). Receptor masking is also documented. In Pseudomonas aeruginosa, glycosylation of type IV pili protects against certain pilus-specific phages by blocking adsorption, and specific phage tail proteins can overcome it [PMID 29133883](https://pubmed.ncbi.nlm.nih.gov/29133883/). In the E. coli–phage λ model system, quorum-sensing signals (AHLs) reduce λ receptor numbers, which gives a 2-fold reduction in the adsorption rate. The abstract describes this as a proof-of-principle study [PMID 23422409](https://pubmed.ncbi.nlm.nih.gov/23422409/).

Defense systems also matter. In a panel of P. aeruginosa clinical isolates with host range data for 70 phages, strains with more antiphage systems, predicted with PADLOC, tended to be more phage resistant. The study calls this a correlation and not a demonstration of causation [PMID 38338703](https://pubmed.ncbi.nlm.nih.gov/38338703/). Synthetic Klebsiella phages with swapped genomic scaffolds replicated better on some strains than wild-type phages. The authors suggest, presumably, that this reflects evasion of host anti-phage defenses, while capsular specificity followed the tailspike protein [PMID 40725069](https://pubmed.ncbi.nlm.nih.gov/40725069/). A review of phage engineering lists receptor modification and activation of antiviral defense systems as complicating phage therapy [PMID 40216545](https://pubmed.ncbi.nlm.nih.gov/40216545/).

The corpus's reading of the E. coli panel (188 strains, 96 phages) is consistent with this literature. It reports that adsorption factors outweigh defense systems, and it links lambda's 0.5% infection rate to ManYZ variation or loss. The Salmonella result [PMID 42849435](https://pubmed.ncbi.nlm.nih.gov/42849435/) and the λ receptor work [PMID 23422409](https://pubmed.ncbi.nlm.nih.gov/23422409/) support the receptor emphasis. The ManYZ link remains an interpretation in the corpus and was not tested here.

The corpus's Klebsiella SNIPE proposal extends this literature without confirming it. The finding is one DUF4041 description covering 3 proteins of 558 aa in Klebsiella, and it rests on annotation counts alone. The Pseudomonas correlation [PMID 38338703](https://pubmed.ncbi.nlm.nih.gov/38338703/) and the Klebsiella scaffold result [PMID 40725069](https://pubmed.ncbi.nlm.nih.gov/40725069/) make a therapy-relevant role for defense genes plausible. None of the candidate papers examines SNIPE or ManYZ-linked defense, so that specific hypothesis is novel. The apparent tension in the hub, between receptor primacy and a defense system affecting therapy, is softened by the Salmonella finding. There, receptors explained about 67% of susceptibility and a defense factor accounted for part of the remainder [PMID 42849435](https://pubmed.ncbi.nlm.nih.gov/42849435/).

## Infection data from the E. coli panel

The phagefoundry_strain_modelling database holds the Gaborieau et al. 2024 (*Nature Microbiology*) data: 188 *E. coli* strains (ECOR, NILS and clinical/environmental isolates) × 96 phages (41 Podoviridae, 32 Myoviridae, 23 Siphoviridae), giving 17,672 binary infection outcomes. [src: discoveries, snipe_defense_system] The overall infection rate is 22% (3,929 positive / 13,743 negative). [src: snipe_defense_system] A machine-learning model trained on 1,582 gene-cluster presence/absence features reached AUC (area under curve) = 0.883 and accuracy 84.3%, with SHAP (Shapley additive explanations) importance scores. [src: discoveries, snipe_defense_system]

The report states that the Gaborieau paper identifies "adsorption factors" (surface receptors), not antiphage defense systems, as the primary predictors of phage-host interaction. [src: snipe_defense_system] Host range differs sharply by phage family in this panel, which fits a receptor-driven picture:

| Family | Infection rate | Report's reading |
|---|---|---|
| Myoviridae | 43.4% (2,531/5,828) | Broad host range, tail fibers, not ManYZ-dependent [src: snipe_defense_system] |
| Podoviridae | 13.0% (978/7,520) | Moderate host range [src: snipe_defense_system] |
| Siphoviridae | 9.7% (420/4,324) | Narrow host range [src: snipe_defense_system] |

The extreme case is Lambdavirus 411_P1 (phage lambda; see [[entities/bacteriophage-lambda]]). It infects only 1 of 188 strains (NILS06), a 0.5% rate and the lowest of any phage in the dataset. [src: snipe_defense_system] The report reads this as consistent with widespread ManYZ variation or loss giving near-universal lambda resistance. [src: snipe_defense_system, discoveries] This is an interpretation, not a direct test of ManYZ status in the strains. ManYZ is the mannose transporter that lambda uses for DNA injection [src: discoveries]; see [[entities/manxyz-mannose-phosphotransferase-system]].

## Defense systems in four PhageFoundry pathogens

[[entities/snipe]] is a defense that targets the adsorption/injection step by cleaving DNA during ManYZ transit. The report says the receptor-first conclusion directly supports SNIPE's niche. [src: snipe_defense_system] Counts of defense-related annotations in four PhageFoundry species:

| Species | DUF4041 | GIY-YIG | Nuclease | Restriction | Abortive infection |
|---|---|---|---|---|---|
| *Klebsiella* | 1 | 1 | 98 | 42 | 2 [src: snipe_defense_system] |
| *Acinetobacter* | 0 | 3 | 91 | 33 | 2 [src: snipe_defense_system] |
| *P. aeruginosa* | 0 | 2 | 125 | 54 | 2 [src: snipe_defense_system] |
| *P. viridiflava* | 0 | 0 | 90 | 41 | 1 [src: snipe_defense_system] |

Only [[entities/klebsiella]] has DUF4041, with 3 proteins of 558 aa each. That length matches the characterized *E. coli* SNIPE protein, which strongly suggests full-length two-domain (PF13250 + PF13455) SNIPE proteins. Klebsiella also has 28 mannose PTS IID (ManZ) and 1 mannose PTS IIA (ManX) eggNOG proteins. Its PF02378 (ManY family) annotations number 4,619, against 891 in *Acinetobacter*, 1,067 in *P. aeruginosa* and 260 in *P. viridiflava*. PF00358 (ManX family) has 571 annotations in Klebsiella and 0 in the other three. Klebsiella is the only species with both SNIPE and PF00358 by exact Pfam accession. The report reads this co-occurrence as consistent with SNIPE defending ManYZ pores that provide a phage entry route. [src: snipe_defense_system]

## Implications for phage therapy

The report proposes that SNIPE could affect phage therapy efficacy in Klebsiella, a key therapy target, because DUF4041 was detected there. [src: discoveries, snipe_defense_system] This is a hypothesis from annotation presence. It sits beside the receptor-first result: if receptors dominate host range, a defense acting at the receptor step is where the two determinants meet. A broader view is that defense repertoires vary across phyla, with about 5 systems per genome on average. That finding predicts, but did not directly test, the arms-race hypothesis at pangenome scale. [src: phage_defense_arsenal] A separate report suggests arms races are most intense in human-associated niches. [src: prophage_ecology] One report expects its focused 7-system panel to generalize and proposes a larger panel for defense-repertoire principal-component analysis and genus-level clustering of defensive phenotype. [src: phage_defense_arsenal]

## Caveats

- PhageFoundry gives genome annotations only (GenomeDepot format), with no fitness/TnSeq (transposon sequencing) tables, so there is no Klebsiella-specific SNIPE or ManYZ fitness data here. [src: snipe_defense_system] Producing it would need new mutant libraries in natural SNIPE carriers such as *K. pneumoniae* NCTC9140 or HS11286. [src: snipe_defense_system]
- The susceptibility matrix is binary, with no titer or burst size. Real cocktail dosing also depends on burst size, receptor-binding kinetics and gastric passage survival, which that project left out of scope. [src: ibd_phage_targeting]
- For an IBD phage-therapy program, a separate report names gut-anaerobe phage availability as the structural ceiling on cocktail completeness. [src: ibd_phage_targeting] See [[concepts/phage-availability-for-gut-pathobionts-and-the-gut-anaerobe-phage-gap]].

## Open Directions

- Test the ManYZ-loss reading of the lambda result by scanning the 188 *E. coli* genomes for ManY/ManZ presence and integrity, then compare against infection by 411_P1 and ManYZ-dependent phages. This would turn an interpretation into a test.
- Add defense-system annotations from a larger panel to the SHAP feature set, to ask directly whether defense features rank below receptor features.
- Screen Klebsiella phages for ManYZ-dependent entry and test them against SNIPE-carrying and non-carrying isolates, to check whether SNIPE limits therapy.
- Build mutant libraries in SNIPE-carrying Klebsiella to measure fitness of SNIPE and ManYZ genes.
