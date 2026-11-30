<!-- tension-hash: 18df8a62631eae5a -->
# AMR Count Rising With Pangenome Openness Versus AMR Variability Falling With It

Two projects relate antimicrobial resistance (AMR) to pangenome openness and appear to point in opposite directions. One reports that AMR count rises with openness within 8/10 phyla. [src: amr_pangenome_atlas] The other reports that AMR variability falls with openness (rho = -0.193). [src: amr_strain_variation] The question matters because it bears on whether open pangenomes carry more AMR, and on how AMR variation should be read. It sits within [[concepts/pangenome-openness-and-its-correlates]].

## Evidence Sides

**Side A: AMR count rises with openness**

- AMR count rises with openness within 8/10 phyla. [src: amr_pangenome_atlas]
- The direction is positive. The denominator is phyla, with 8 of 10 showing the pattern. [src: amr_pangenome_atlas]

**Side B: AMR variability falls with openness**

- AMR variability falls with openness (rho = -0.193). [src: amr_strain_variation]
- The direction is negative. The measure is variability, not count. [src: amr_strain_variation]
- The report offers a threshold artifact as the explanation. [src: amr_strain_variation]

The page does not average the two results or prefer either.

## Possible Reconciliations

- **Hypothesis 1: threshold artifact.** The report offers a threshold artifact as the explanation for the falling variability. [src: amr_strain_variation] If that holds, the variability result would reflect how variability is measured and would not contradict the count result. This is the report's proposal and stays a hypothesis here.
- **Hypothesis 2: different quantities.** Count and variability are different measures. Both could change with openness in different directions without logical conflict. The tension text does not establish this.

## Resolving Work

- **Data:** the species-level AMR variability values behind the negative correlation. **Method:** recompute the correlation with openness at several thresholds. **Question:** does the negative direction persist when the threshold changes, or does it disappear, as a threshold artifact would predict?
- **Data:** the phyla used for the count result. **Method:** compute the variability-versus-openness correlation within each phylum. **Question:** does variability fall with openness in the same phyla where count rises?
- **Data:** AMR genes of both projects, matched by species. **Method:** put count and variability on one species set. **Question:** do the two projects' species and AMR definitions agree enough to compare directly?
- **Data:** the rarely occurring AMR genes in open pangenomes. **Method:** compare variability with and without these genes. **Question:** do rare genes drive the negative association?
