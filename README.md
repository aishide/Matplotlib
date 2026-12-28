<div align="center">
  <img src="https://matplotlib.org/_static/logo_dark.svg" alt="Matplotlib Logo" width="400">
  
  <h1>Matplotlib: Visualization with Python</h1>
  
  <p>
    <strong>A comprehensive library for creating static, animated, and interactive visualizations in Python.</strong>
  </p>

  <p>
    <a href="https://pypi.org/project/matplotlib/"><img src="https://img.shields.io/pypi/v/matplotlib.svg" alt="PyPI Version"></a>
    <a href="https://pypi.org/project/matplotlib/"><img src="https://img.shields.io/pypi/pyversions/matplotlib.svg" alt="Python Versions"></a>
    <a href="https://anaconda.org/conda-forge/matplotlib"><img src="https://img.shields.io/conda/vn/conda-forge/matplotlib.svg" alt="Conda Version"></a>
    <a href="https://github.com/matplotlib/matplotlib/blob/main/LICENSE/LICENSE"><img src="https://img.shields.io/badge/License-PSF-blue.svg" alt="License"></a>
    <a href="https://discourse.matplotlib.org/"><img src="https://img.shields.io/badge/Discourse-Forum-orange.svg" alt="Discourse"></a>
    <a href="https://doi.org/10.1109/MCSE.2007.55"><img src="https://img.shields.io/badge/DOI-10.1109%2FMCSE.2007.55-blue.svg" alt="DOI"></a>
  </p>
</div>

---

## Table of Contents
- [Overview](#overview)
- [Key Features](#key-features)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Documentation & Resources](#documentation--resources)
- [Community & Support](#community--support)
- [Contributing](#contributing)
- [Citing Matplotlib](#citing-matplotlib)
- [License](#license)

---

## Overview

Matplotlib makes easy things easy and hard things possible. Whether you are a scientist publishing a paper, a data analyst exploring a dataset, or a developer building an interactive dashboard, Matplotlib provides the tools to turn data into clear, compelling visuals.

## Key Features

- **Publication-Quality Plots:** Generate high-resolution, print-ready figures in PNG, PDF, SVG, EPS, and more.
- **Interactive Figures:** Zoom, pan, inspect coordinates, and dynamically update plots in desktop GUIs (Qt, Tkinter, WX, GTK) or Jupyter notebooks.
- **Full Customization:** Control every element of a figure—line styles, font properties, axes properties, color maps, and complex grid layouts.
- **Rich Ecosystem:** Serve as the foundation for a massive array of third-party packages like [Seaborn](https://seaborn.pydata.org/), [Cartopy](https://scitools.org.uk/cartopy/), [Pandas](https://pandas.pydata.org/), and [Yellowbrick](https://www.scikit-yb.org/).

## Installation

Matplotlib is supported on Windows, macOS, and Linux. Install it using your preferred package manager:

### Using `pip` (Recommended)
```bash
pip install matplotlib
```

### Using `conda`
```bash
conda install -c conda-forge matplotlib
```

### Installing from Source (For Developers)
If you want to contribute or test the latest features:
```bash
git clone https://github.com/matplotlib/matplotlib.git
cd matplotlib
pip install --no-build-isolation --editable .[dev]
```

> For troubleshooting and system-specific dependencies, refer to the [official installation guide](https://matplotlib.org/stable/users/installing/index.html).

## Quick Start

### 1. Basic Line Plot
```python
import matplotlib.pyplot as plt
import numpy as np

# Generate data
x = np.linspace(0, 2 * np.pi, 200)
y = np.sin(x)

# Create figure and axes using the object-oriented API
fig, ax = plt.subplots(figsize=(8, 4))

# Plot data with styling
ax.plot(x, y, label='$\sin(x)$', color='#1f77b4', linewidth=2.5)

# Customize labels, title, and grid
ax.set_title('Simple Sine Wave', fontsize=14, fontweight='bold')
ax.set_xlabel('Angle (radians)')
ax.set_ylabel('Amplitude')
ax.legend(loc='upper right')
ax.grid(True, linestyle='--', alpha=0.6)

# Display the figure
plt.tight_layout()
plt.show()
```

### 2. Multi-Panel Subplots
```python
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))

# Left plot: Scatter
rng = np.random.default_rng(42)
ax1.scatter(rng.normal(size=100), rng.normal(size=100), alpha=0.7, c='#ff7f0e')
ax1.set_title('Scatter Plot')

# Right plot: Histogram
ax2.hist(rng.normal(size=1000), bins=25, color='#2ca02c', edgecolor='white')
ax2.set_title('Histogram')

plt.tight_layout()
plt.show()
```

## Documentation & Resources

| Resource | Description |
| :--- | :--- |
| **[User Guide](https://matplotlib.org/stable/users/index.html)** | Comprehensive documentation covering core concepts and APIs. |
| **[Example Gallery](https://matplotlib.org/stable/gallery/index.html)** | Hundreds of ready-to-run visual examples with source code. |
| **[Tutorials](https://matplotlib.org/stable/tutorials/index.html)** | Step-by-step guides for beginners and advanced users alike. |
| **[Cheat Sheets](https://matplotlib.org/cheatsheets/)** | Printable PDF quick-reference guides for layouts, colormaps, and syntax. |

## Community & Support

Need help or want to get involved?
- **Questions & Discussions:** Visit the [Matplotlib Discourse Forum](https://discourse.matplotlib.org/).
- **Bug Reports & Feature Requests:** Open an issue on [GitHub Issues](https://github.com/matplotlib/matplotlib/issues).
- **Developer Chat:** Join the real-time conversation on [Gitter](https://gitter.im/matplotlib/matplotlib).
- **Code of Conduct:** We are committed to providing a welcoming environment. Please read our [Code of Conduct](https://matplotlib.org/stable/devel/code_of_conduct.html).

## Contributing

Matplotlib is a community-driven, open-source project supported by NumFOCUS. Contributions of all kinds—code, documentation, bug reports, testing, and ideas—are warmly welcomed!

1. Fork the repository and create a new branch.
2. Follow the setup steps in the [Contributing Guide](https://matplotlib.org/stable/devel/contributing.html).
3. Run the test suite locally using `pytest` to ensure everything passes.
4. Submit a pull request with a clear description of your changes.

## Citing Matplotlib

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

## License

Matplotlib is released under a [PSF-based license](https://matplotlib.org/stable/users/project/license.html).
