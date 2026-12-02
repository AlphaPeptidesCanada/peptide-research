# Molecular reference data

The CSV contains three defined reference species used in the Alpha Peptides Canada research notebooks. Each row includes a chemical identifier, source URL, formula, sequence or ligand, calculated average mass and identity note.

**Version:** 1.0 · December 2, 2026

- [Download or inspect reference data](peptide-reference-data.csv)
- [Molecular formula calculator](molecular_properties.py)
- [Calculator tests](test_molecular_properties.py)
- [Interactive Google Colab notebook](https://colab.research.google.com/github/AlphaPeptidesCanada/peptide-research/blob/main/Peptide-Molecular-Formula-and-Mass-Calculator.ipynb)

## Reproduce locally

Python 3; no third-party packages required.

```sh
python molecular_properties.py C62H98N16O22
python -m unittest test_molecular_properties
```

Average masses use rounded conventional standard atomic weights from [CIAAW](https://ciaaw.org/atomic-weights.htm), not monoisotopic masses or measured spectra. Source identifiers distinguish the molecular species from product names, salts, blends and alternative coordination representations. The dataset is a small curated reference, not a comprehensive chemical database or an experimental assay.

## Citation

Alpha Peptides Canada. *Molecular reference data and formula mass calculator*. Version 1.0, 2026. https://github.com/AlphaPeptidesCanada/peptide-research

Publisher disclosure: a commercial supplier, not an independent laboratory. AI-assisted preparation; no independent scientific review claimed. No commercial batch or human-use claims are supported by these calculations.
