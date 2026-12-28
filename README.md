<div align="center">

<img src="image_fce7dd.png" alt="Matplotlib Banner" width="750"/>

### **Visualization with Python**

[![PyPI version](https://img.shields.io/pypi/v/matplotlib?color=11557c&style=for-the-badge&logo=pypi&logoColor=white)](https://pypi.org/project/matplotlib/)
[![Conda Version](https://img.shields.io/conda/vn/conda-forge/matplotlib?color=44A833&style=for-the-badge&logo=anaconda&logoColor=white)](https://anaconda.org/conda-forge/matplotlib)
[![Python Versions](https://img.shields.io/pypi/pyversions/matplotlib?color=3776AB&style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-PSF--based-ff69b4?style=for-the-badge)](https://matplotlib.org/stable/users/project/license.html)
[![Downloads](https://img.shields.io/pypi/dm/matplotlib?color=ff7f0e&style=for-the-badge)](https://pypistats.org/packages/matplotlib)
[![NumFOCUS](https://img.shields.io/badge/NumFOCUS-Affiliated%20Project-00599C?style=for-the-badge&logo=numfocus&logoColor=white)](https://numfocus.org/)

<p>
  <a href="#-overview"><img src="https://img.shields.io/badge/Overview-1f77b4?style=flat-square" alt="Overview"></a>
  <a href="#-key-features"><img src="https://img.shields.io/badge/Features-ff7f0e?style=flat-square" alt="Features"></a>
  <a href="#-visual-showcase"><img src="https://img.shields.io/badge/Gallery-2ca02c?style=flat-square" alt="Gallery"></a>
  <a href="#-installation"><img src="https://img.shields.io/badge/Install-d62728?style=flat-square" alt="Install"></a>
  <a href="#-quick-start-interactive"><img src="https://img.shields.io/badge/Quick_Start-9467bd?style=flat-square" alt="Quick Start"></a>
  <a href="#-community--support"><img src="https://img.shields.io/badge/Community-17becf?style=flat-square" alt="Community"></a>
</p>

</div>

---

## 📑 Table of Contents

* [🌟 Overview](#-overview)
* [🚀 Key Features](#-key-features)
* [🎨 Visual Showcase](#-visual-showcase)
* [📦 Installation](#-installation)
* [⚡ Quick Start (Interactive)](#-quick-start-interactive)
* [📚 Documentation & Resources](#-documentation--resources)
* [🤝 Community & Support](#-community--support)
* [🛠️ Contributing](#️-contributing)
* [📄 Citing Matplotlib](#-citing-matplotlib)
* [⚖️ License](#️-license)

---

## 🌟 Overview

> **Matplotlib** makes **easy things easy** and **hard things possible**. Whether you are a scientist publishing a paper, a data analyst exploring a dataset, or a developer building an interactive dashboard, Matplotlib provides the tools to turn data into clear, compelling, publication-quality visuals.

![Matplotlib divider](https://img.shields.io/badge/%E2%9C%A8_Explore_the_Ecosystem-%231f77b4?style=for-the-badge)

---

## 🚀 Key Features

<div align="center">

| 🎨 **Publication-Quality** | 🕹️ **Interactive Figures** |
| :--- | :--- |
| Export crisp, vector-quality graphics in **PNG, PDF, SVG, and EPS** with LaTeX text rendering and custom styling. | Zoom, pan, and update plots dynamically across Jupyter notebooks, **Qt, Tk, wx**, and web backends. |
| **🧩 Rich Plot Library** | **🔧 Deeply Customizable** |
| Create line plots, scatter plots, bar charts, histograms, heatmaps, contours, and **3D visualizations**. | Fine-tune every visual element—ticks, spines, colormaps, annotations, and multi-panel grid layouts. |

</div>

---

## 🎨 Visual Showcase

Explore just a fraction of what you can build—click any colorful card below to jump straight to its official gallery examples:

<div align="center">

| 📈 **Lines, Bars & Markers** | 🫧 **Statistical Distributions** | 🌐 **3D Plotting** |
| :---: | :---: | :---: |
| ![Lines Badge](https://img.shields.io/badge/Explore-Lines_%26_Bars-1f77b4?style=for-the-badge&logo=plotly&logoColor=white) | ![Stats Badge](https://img.shields.io/badge/Explore-Statistics-ff7f0e?style=for-the-badge&logo=chartdotjs&logoColor=white) | ![3D Badge](https://img.shields.io/badge/Explore-3D_Plots-2ca02c?style=for-the-badge&logo=blender&logoColor=white) |
| Classic curves, grouped bars, error bars & stem plots | Violin plots, box plots, histograms & hexbin maps | Surfaces, wireframes, 3D scatter & volumetric data |
| [**View Examples →**](https://matplotlib.org/stable/gallery/lines_bars_and_markers/index.html) | [**View Examples →**](https://matplotlib.org/stable/gallery/statistics/index.html) | [**View Examples →**](https://matplotlib.org/stable/gallery/mplot3d/index.html) |

</div>

---

## 📦 Installation

Matplotlib is supported on **Windows** ![Windows](https://img.shields.io/badge/-0078D6?style=flat-square&logo=windows&logoColor=white), **macOS** ![macOS](https://img.shields.io/badge/-000000?style=flat-square&logo=apple&logoColor=white), and **Linux** ![Linux](https://img.shields.io/badge/-FCC624?style=flat-square&logo=linux&logoColor=black). Install it using your preferred package manager:

### 🐍 Using `pip` (Recommended)

```bash
pip install matplotlib
```

### 🟢 Using `conda`

```bash
conda install -c conda-forge matplotlib
```

<details>
<summary><b>🛠️ Install from source (for contributors & nightly builds)</b></summary>

<br>

```bash
git clone https://github.com/matplotlib/matplotlib.git
cd matplotlib
pip install --no-build-isolation --editable .[dev]
```

</details>

> 💡 **Tip:** For troubleshooting and system-specific dependencies, refer to the [official installation guide](https://matplotlib.org/stable/users/installing/index.html).

---

## ⚡ Quick Start (Interactive)

Click the colorful dropdowns below to reveal copy-paste ready Python snippets!

<details open>
<summary><b>🔵 1. Classic Styled Sine Wave</b></summary>

<br>

```python
import matplotlib.pyplot as plt
import numpy as np

# Generate data
x = np.linspace(0, 2 * np.pi, 200)
y = np.sin(x)

# Create figure and axes using the object-oriented API
fig, ax = plt.subplots(figsize=(8, 4))

# Plot data with styling
ax.plot(x, y, label=r'$\sin(x)$', color='#1f77b4', linewidth=2.5)

# Customize labels, title, and grid
ax.set_title('Simple Sine Wave', fontsize=14, fontweight='bold', color='#11557c')
ax.set_xlabel('Angle (radians)')
ax.set_ylabel('Amplitude')
ax.legend(loc='upper right')
ax.grid(True, linestyle='--', alpha=0.6)

# Display the figure
plt.tight_layout()
plt.show()
```

</details>

<details>
<summary><b>🟠 2. Multi-Panel Subplots (Scatter & Histogram)</b></summary>

<br>

```python
import matplotlib.pyplot as plt
import numpy as np

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))

# Left plot: Scatter
rng = np.random.default_rng(42)
ax1.scatter(rng.normal(size=100), rng.normal(size=100), alpha=0.75, c='#ff7f0e', edgecolors='white')
ax1.set_title('Scatter Plot', color='#d65f00', fontweight='bold')

# Right plot: Histogram
ax2.hist(rng.normal(size=1000), bins=25, color='#2ca02c', edgecolor='white', alpha=0.85)
ax2.set_title('Histogram', color='#1e731e', fontweight='bold')

plt.tight_layout()
plt.show()
```

</details>

---

## 📚 Documentation & Resources

| Resource | Badge | Description |
| :--- | :---: | :--- |
| [**📖 User Guide**](https://matplotlib.org/stable/users/index.html) | ![Docs](https://img.shields.io/badge/Docs-Read-1f77b4?style=flat-square) | Comprehensive documentation covering core concepts and APIs. |
| [**🖼️ Example Gallery**](https://matplotlib.org/stable/gallery/index.html) | ![Gallery](https://img.shields.io/badge/Gallery-Explore-ff7f0e?style=flat-square) | Hundreds of ready-to-run visual examples with source code. |
| [**🎓 Tutorials**](https://matplotlib.org/stable/tutorials/index.html) | ![Tutorials](https://img.shields.io/badge/Learn-Start-2ca02c?style=flat-square) | Step-by-step guides for beginners and advanced users alike. |
| [**📑 Cheat Sheets**](https://matplotlib.org/cheatsheets/) | ![Cheat Sheets](https://img.shields.io/badge/PDF-Download-9467bd?style=flat-square) | Printable PDF quick-reference guides for layouts, colormaps, and syntax. |

---

## 🤝 Community & Support

Need help or want to get involved?

<p align="center">
  <a href="https://discourse.matplotlib.org/"><img src="https://img.shields.io/badge/Discourse-Forum-2ca02c?style=for-the-badge&logo=discourse&logoColor=white" alt="Discourse"></a>
  <a href="https://github.com/matplotlib/matplotlib/issues"><img src="https://img.shields.io/badge/GitHub-Issues-d62728?style=for-the-badge&logo=github&logoColor=white" alt="GitHub Issues"></a>
  <a href="https://gitter.im/matplotlib/matplotlib"><img src="https://img.shields.io/badge/Gitter-Chat-9467bd?style=for-the-badge&logo=gitter&logoColor=white" alt="Gitter"></a>
  <a href="https://matplotlib.org/stable/devel/code_of_conduct.html"><img src="https://img.shields.io/badge/Code_of_Conduct-Be_Kind-e377c2?style=for-the-badge" alt="Code of Conduct"></a>
</p>

---

## 🛠️ Contributing

Matplotlib is a community-driven, open-source project supported by **NumFOCUS**. Contributions of all kinds—code, documentation, bug reports, testing, and ideas—are warmly welcomed!

1. Fork the repository and create a new branch.
2. Follow the setup steps in the [Contributing Guide](https://matplotlib.org/stable/devel/contributing.html).
3. Run the test suite locally using `pytest` to ensure everything passes.
4. Submit a pull request with a clear description of your changes.

---

## 📄 Citing Matplotlib

If Matplotlib contributes to a project that leads to a scientific publication, please acknowledge this work by citing the paper below:

<details>
<summary><b>📑 Click to expand BibTeX citation</b></summary>

<br>

```bibtex
@Article{Hunter:2007,
  Author    = {Hunter, J. D.},
  Title     = {Matplotlib: A 2D graphics environment},
  Journal   = {Computing in Science \& Engineering},
  Volume    = {9},
  Number    = {3},
  Pages     = {90--95},
  abstract  = {Matplotlib is a 2D graphics package used for Python for
  application development, interactive scripting, and publication-quality
  image generation across user interfaces and operating systems.},
  publisher = {IEEE COMPUTER SOC},
  doi       = {10.1109/MCSE.2007.55},
  year      = {2007}
}
```

</details>

---

## ⚖️ License

<div align="center">

Matplotlib is released under a [**PSF-based license**](https://matplotlib.org/stable/users/project/license.html).

![Made with Python](https://img.shields.io/badge/Made%20with-Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Open Source Love](https://img.shields.io/badge/Open%20Source-%E2%9D%A4-ff69b4?style=for-the-badge)

</div>
