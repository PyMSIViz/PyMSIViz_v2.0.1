<p align="center">
  <img src="docs/logo_pymsiviz_rect01.png" width="700" alt="PyMSIViz logo">
</p>

<h2 align="center">PyMSIViz</h2>

<p align="center">
<p align="justify">A graphical interface for viewing imzML data and comparing regions of interest</p>
</p>
<p align="center">
  <img src="https://img.shields.io/badge/version-2.0.1-blue" alt="Version 2.0.1">
  <img src="https://img.shields.io/badge/python-3.9%2B-blue" alt="Python 3.9+">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="MIT license">
  <img src="https://img.shields.io/badge/MSI-imzML-orange" alt="imzML">
  <img src="https://img.shields.io/badge/GUI-PyQt5-blueviolet" alt="PyQt5 GUI">
</p>

## Overview

<p align="justify"><strong>PyMSIViz</strong> is a Python-based graphical user interface for viewing mass spectrometry imaging (MSI) data in the imzML format and exploring regions of interest (ROIs). It reads imzML files with the open-source <strong>pyimzml</strong> parser (Alexandrov et al.). The interface can be used to display ion images for selected <em>m/z</em> values, apply total ion count (TIC) normalization, view the pixel-wise ratio of two ions, and draw rectangular or freehand ROIs. Basic statistical comparisons between ROIs are included: Mann–Whitney U and Kruskal–Wallis tests, one-way ANOVA, Benjamini–Hochberg correction, Cliff's delta, and volcano plots. These comparisons treat pixels as observations and are intended for exploratory use. For ions up to <em>m/z</em> 1100, the program can list possible compounds by mass using PubChem and open LIPID MAPS or METASPACE in the browser. The listed compounds are suggestions based on mass alone and do not confirm identity.</p>

## Version 2.0.1

<p align="justify">This repository contains <strong>PyMSIViz v2.0.1</strong>.</p>

## Installation

<p align="justify"><strong>Requirements:</strong> Python 3.9 or later. Python package dependencies are listed in <code>requirements.txt</code>.</p>

```bash
git clone https://github.com/betulkarabudak/PyMSIViz_v2.0.1.git
cd PyMSIViz_v2.0.1
python -m pip install -r requirements.txt
python main.py
```

## Workflow

1. **Load:** Open an `.imzML` file. Its corresponding `.ibd` file must be in the same directory. Spectra are accessed on demand.
2. **Spectrum:** View a global spectrum from up to 3,000 randomly sampled pixels (600 for datasets over 5 GB). The mean is used by default; the median is used when the file name indicates MALDI or LA-ESI data. Highlight the five most intense suggested peaks or generate an ion image using **Top Peak → Image 1**.
3. **Ion images:** Enter the target *m/z*, absolute tolerance (**±Da**), and z-plane. Display up to three ion images in separate tabs, or the pixel-wise ratio of two ions. TIC normalization is optional. Colormap and interpolation settings affect visualization only.
4. **ROI:** Draw rectangular or freehand (lasso) ROIs, save or overlay regions, and export ROI summary statistics to CSV.
5. **Statistics:** Compare two ROIs using intensity distributions, Mann–Whitney U tests and Cliff's delta; compare three or more ROIs using Kruskal–Wallis or ANOVA with pairwise comparisons; or generate an ROI-based volcano plot from selected high-intensity peaks. Multiple pairwise tests use Benjamini–Hochberg correction where applicable.
6. **Online Identification:** Click **🌐 Online Search (m/z)** to query the PubChem REST API by mass for ions up to *m/z* 1100 ($[M+H]^+$ and $[M+Na]^+$ in positive mode, $[M-H]^-$ and $[M+HCOO]^-$ in negative mode) and view the listed candidate compounds and their PubChem records. LIPID MAPS and METASPACE can be opened in your browser. Candidates are matched by mass only.

<p align="center"><img src="docs/pymsiviz_01.png" width="1000" alt="Global MSI spectrum"></p>

**Figure 1.** Global spectrum with five suggested high-intensity peaks.

<p align="center"><img src="docs/pymsiviz_02.png" width="1000" alt="Ion image and statistical visualizations"></p>

**Figure 2.** Ion image display with adjustable colormap and interpolation, alongside statistical plots.

<p align="center"><img src="docs/pymsiviz_03.png" width="1000" alt="ROI selection"></p>

**Figure 3.** Interactive rectangular and lasso ROI selection.

<p align="center"><img src="docs/pymsiviz_04.png" width="1000" alt="ROI statistics and volcano analysis"></p>

**Figure 4.** ROI-based statistical comparison and volcano plot.

### Mass tolerance convention (`tol`, Da)

<p align="justify">The parameter <code>tol</code> represents the <strong>absolute half-width</strong> of the <em>m/z</em> extraction window, measured in daltons (Da). Intensities are extracted from <strong>[target m/z − tol, target m/z + tol]</strong>. For example, a target <em>m/z</em> of <strong>569.352</strong> and <code>tol = 0.5</code> correspond to <strong>568.852–569.852 m/z</strong> (full window width <strong>1.0 Da</strong>). <code>tol</code> is a parameter name, not a unit. The interface specifies tolerance in Da rather than ppm; users should select tolerances appropriate to their acquisition and mass calibration.</p>

## Interpreting ROI statistics

<p align="justify">Adjacent MSI pixels may be spatially autocorrelated. Statistical tests treating pixels as independent observations can therefore report overly optimistic significance, especially for large ROIs. Pixel-wise ROI comparisons are intended primarily for <strong>exploratory analysis</strong>, not as a substitute for independent biological replicates.</p>

- Consider effect size (including Cliff's delta), fold change, intensity distribution and spatial context alongside adjusted p-values.
- For volcano exploration, a combined threshold such as **q < 0.05** and **|log₂ fold change| > 0.5** can be used, with appropriate caution about pixel dependence.
- When spatial dependence matters, consider spatially informed sampling or analysis methods.
- Draw biological conclusions from independently replicated samples and suitable sample-level analyses.

## Testing and reproducibility

<p align="justify">The repository includes automated tests in <code>tests/</code>. Run them from the project root:</p>

```bash
python -m unittest discover -s tests -v
```

<p align="justify">Automated unit tests assess selected functions; they do <strong>not</strong> independently establish cross-platform GUI compatibility, agreement with other MSI software, or biological validity. Experimental and simulation-based numerical checks are discussed in the accompanying scientific work; their underlying validation scripts and reports are <strong>not included in this distribution</strong>.</p>

## Acknowledgements & Dependencies

<p align="justify">PyMSIViz builds upon open-source standards and community-developed tools:</p>

- **pyimzml:** imzML parsing is powered by the open-source `pyimzml` parser developed by the Alexandrov Team:
  - Alexandrov, T. et al. *pyimzml: A Python module to read and write imzML files*. [GitHub](https://github.com/alexandrovteam/pyimzml).
  - Schramm, T. et al. (2012). *imzML — a common data format for the flexible exchange and processing of mass spectrometry imaging data*. Journal of Proteomics, 75(16), 5106–5110.
- **REST APIs:** Candidate compound lookup queries the PubChem RESTful web service; LIPID MAPS and METASPACE are opened as external links.

## Authors

Betül Karabudak, Serhat Öztürk, Bekir Salih, Hakan Yılmaz, H. Mehmet Kayılı

## License

<p align="justify">Released under the <strong>MIT License</strong>. See <a href="LICENSE"><code>LICENSE</code></a>.</p>
