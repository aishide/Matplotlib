<div align="center">

<a href="https://matplotlib.org/">
  <img src="https://matplotlib.org/stable/_images/sphx_glr_logos2_003.png" alt="Matplotlib Logo" width="420">
</a>
<img src="image_fce7dd.png" alt="Matplotlib Logo" width="520" />

### **Visualization with Python**

[![PyPI](https://img.shields.io/pypi/v/matplotlib?color=11557c&style=for-the-badge&logo=pypi&logoColor=white)](https://pypi.org/project/matplotlib/)
[![Python](https://img.shields.io/pypi/pyversions/matplotlib?color=2ca02c&style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-PSF-ff7f0e?style=for-the-badge)](https://matplotlib.org/stable/users/project/license.html)
[![NumFOCUS](https://img.shields.io/badge/Powered%20by-NumFOCUS-9467bd?style=for-the-badge)](https://numfocus.org/)
[![Downloads](https://img.shields.io/pypi/dm/matplotlib?color=17becf&style=for-the-badge)](https://pypistats.org/packages/matplotlib)

<br />

[🌟 Overview](#-overview) • [🚀 Key Features](#-key-features) • [🎨 Visual Showcase](#-visual-showcase) • [📦 Installation](#-installation) • [⚡ Quick Start](#-quick-start-interactive) • [📚 Docs](#-documentation--resources) • [🤝 Community](#-community--support)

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

---

## 🚀 Key Features

| 🎨 **Publication-Quality** | 🕹️ **Interactive Figures** |
| :--- | :--- |
| Export crisp, vector-quality graphics in **PNG, PDF, SVG, and EPS** with LaTeX text rendering and custom styling. | Zoom, pan, and update plots dynamically across Jupyter notebooks, **Qt, Tk, wx**, and web backends. |
| **🧩 Rich Plot Library** | **🔧 Deeply Customizable** |
| Create line plots, scatter plots, bar charts, histograms, heatmaps, contours, and **3D visualizations**. | Fine-tune every visual element—ticks, spines, colormaps, annotations, and multi-panel grid layouts. |

---

## 🎨 Visual Showcase

Explore just a fraction of what you can build—click any colorful card below to jump straight to its official gallery examples:

| 📈 **Lines, Bars & Markers** | 🫧 **Statistical Distributions** | 🌐 **3D Plotting** |
| :---: | :---: | :---: |
| <a href="https://matplotlib.org/stable/gallery/lines_bars_and_markers/index.html"><img src="https://matplotlib.org/stable/_images/sphx_glr_simple_plot_thumb.png" width="240" alt="Lines, Bars & Markers"/></a> | <a href="https://matplotlib.org/stable/gallery/statistics/index.html"><img src="https://matplotlib.org/stable/_images/sphx_glr_violinplot_thumb.png" width="240" alt="Statistical Distributions"/></a> | <a href="https://matplotlib.org/stable/gallery/mplot3d/index.html"><img src="https://matplotlib.org/stable/_images/sphx_glr_surface3d_thumb.png" width="240" alt="3D Plotting"/></a> |
| Classic curves, grouped bars, error bars & stem plots | Violin plots, box plots, histograms & hexbin maps | Surfaces, wireframes, 3D scatter & volumetric data |
| [**View Examples →**](https://matplotlib.org/stable/gallery/lines_bars_and_markers/index.html) | [**View Examples →**](https://matplotlib.org/stable/gallery/statistics/index.html) | [**View Examples →**](https://matplotlib.org/stable/gallery/mplot3d/index.html) |

| 🗺️ **Images & Heatmaps** | 🔷 **Shapes & Collections** | ✨ **Animations & Subplots** |
| :---: | :---: | :---: |
| <a href="https://matplotlib.org/stable/gallery/images_contours_and_fields/index.html"><img src="https://matplotlib.org/stable/_images/sphx_glr_image_annotated_heatmap_thumb.png" width="240" alt="Images & Heatmaps"/></a> | <a href="https://matplotlib.org/stable/gallery/shapes_and_collections/index.html"><img src="https://matplotlib.org/stable/_images/sphx_glr_scatter_star_poly_thumb.png" width="240" alt="Shapes & Collections"/></a> | <a href="https://matplotlib.org/stable/gallery/animation/index.html"><img src="https://matplotlib.org/stable/_images/sphx_glr_subplots_demo_thumb.png" width="240" alt="Subplots & Layouts"/></a> |
| Annotated heatmaps, contours & vector fields | Polygons, patches, scatter styles & artists | Multi-panel layouts, animations & custom grids |
| [**View Examples →**](https://matplotlib.org/stable/gallery/images_contours_and_fields/index.html) | [**View Examples →**](https://matplotlib.org/stable/gallery/shapes_and_collections/index.html) | [**View Examples →**](https://matplotlib.org/stable/gallery/animation/index.html) |

---

## 📦 Installation

Matplotlib is supported on:

![Windows](https://img.shields.io/badge/Windows-0078D6?style=flat-square&logo=windows&logoColor=white)
![macOS](https://img.shields.io/badge/macOS-000000?style=flat-square&logo=apple&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?style=flat-square&logo=linux&logoColor=black)

Install it using your preferred package manager:

### 🐍 Using `pip` (Recommended)

```bash
pip install matplotlib
```

### 🟢 Using `conda`

```bash
conda install -c conda-forge matplotlib
```

### 🛠️ Install from Source (Development)

```bash
git clone https://github.com/matplotlib/matplotlib.git
cd matplotlib
pip install --no-build-isolation --editable .[dev]
```

> 💡 **Tip:** For troubleshooting and system-specific dependencies, refer to the [official installation guide](https://matplotlib.org/stable/users/installing/index.html).

---

## ⚡ Quick Start (Interactive)

Click the colorful dropdowns below to reveal copy-paste ready Python snippets!

<details>
<summary><b>🔵 Example 1: Styled Sine Wave (Click to expand)</b></summary>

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

<br />

<details>
<summary><b>🟠 Example 2: Side-by-Side Scatter & Histogram (Click to expand)</b></summary>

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
| [**📖 User Guide**](https://matplotlib.org/stable/users/index.html) | [![Docs](https://img.shields.io/badge/Docs-Read%20Now-1f77b4?style=flat-square)](https://matplotlib.org/stable/users/index.html) | Comprehensive documentation covering core concepts and APIs. |
| [**🖼️ Example Gallery**](https://matplotlib.org/stable/gallery/index.html) | [![Gallery](https://img.shields.io/badge/Gallery-Explore-ff7f0e?style=flat-square)](https://matplotlib.org/stable/gallery/index.html) | Hundreds of ready-to-run visual examples with source code. |
| [**🎓 Tutorials**](https://matplotlib.org/stable/tutorials/index.html) | [![Tutorials](https://img.shields.io/badge/Tutorials-Learn-2ca02c?style=flat-square)](https://matplotlib.org/stable/tutorials/index.html) | Step-by-step guides for beginners and advanced users alike. |
| [**📑 Cheat Sheets**](https://matplotlib.org/cheatsheets/) | [![Cheat Sheets](https://img.shields.io/badge/PDF-Download-9467bd?style=flat-square)](https://matplotlib.org/cheatsheets/) | Printable PDF quick-reference guides for layouts, colormaps, and syntax. |

---

## 🤝 Community & Support

Need help or want to get involved?

[![Discourse](https://img.shields.io/badge/Discourse-Forum-11557c?style=for-the-badge&logo=discourse&logoColor=white)](https://discourse.matplotlib.org/)
[![GitHub Issues](https://img.shields.io/badge/GitHub-Issues-d62728?style=for-the-badge&logo=github&logoColor=white)](https://github.com/matplotlib/matplotlib/issues)
[![Gitter](https://img.shields.io/badge/Gitter-Chat-17becf?style=for-the-badge&logo=gitter&logoColor=white)](https://gitter.im/matplotlib/matplotlib)
[![Stack Overflow](https://img.shields.io/badge/Stack%20Overflow-Questions-ff7f0e?style=for-the-badge&logo=stackoverflow&logoColor=white)](https://stackoverflow.com/questions/tagged/matplotlib)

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

---

## ⚖️ License

Matplotlib is released under a [**PSF-based license**](https://matplotlib.org/stable/users/project/license.html).

<div align="center">

[![Made with Python](https://img.shields.io/badge/Made%20with-Python-1f77b4?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Open Source](https://img.shields.io/badge/Open%20Source-%E2%9D%A4-e377c2?style=flat-square)](https://github.com/matplotlib/matplotlib)

</div>
