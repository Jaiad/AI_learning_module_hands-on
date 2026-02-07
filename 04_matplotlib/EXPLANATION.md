# Matplotlib Module Detailed Explanation

This document provides an elaborated explanation of the operations covered in the Matplotlib module notebooks. Matplotlib is the foundational plotting library in Python, offering granular control over every aspect of a figure.

## 1. Basic Plots (`01_basic_plots.ipynb`)

Understanding the basic plot types is the first step in data visualization.

### Key Concepts & Operations:

*   **The Anatomy of a Plot:**
    *   **Figure**: The overall window or page that everything is drawn on.
    *   **Axes**: The region of the image with the data space (what we think of as the "plot"). A figure can have multiple axes.

*   **Core Plot Functions:**
    *   `plt.plot(x, y)`: Standard line plot. Good for time series or continuous mathematical functions.
    *   `plt.scatter(x, y)`: Dots without connecting lines. Essential for seeing correlation between two variables or identifying clusters.
    *   `plt.bar(categories, values)`: Vertical bar chart. Best for comparing categorical data.
    *   `plt.barh()`: Horizontal version, good when category names are long.

*   **Aesthetics:**
    *   Colors (`color='r'`, `c='#FF0000'`), Markers (`marker='o'`), and Line Styles (`linestyle='--'`) help distinguish data series.
    *   Labels: `plt.xlabel()`, `plt.ylabel()`, and `plt.title()` are mandatory for any readable chart.

## 2. Histograms & Distributions (`02_histograms_distributions.ipynb`)

These plots help you understand the *underlying structure* of your data (spread, skew, central tendency).

### Key Concepts & Operations:

*   **Histograms (`plt.hist`):**
    *   Bins the data into intervals and counts observations per bin.
    *   Visualizes the probability distribution. Is the data normal (bell curve)? Is it skewed left or right?
    *   `bins` parameter: Controls granularity. Too few bins hide detail; too many create noise.

*   **Box Plots (`plt.boxplot`):**
    *   Statistical summary based on quartiles.
    *   Shows Median (line), Interquartile Range (box), and Whiskers (range excluding outliers).
    *   Dots beyond whiskers indicate statistical outliers.

*   **Violin Plots (`plt.violinplot`):**
    *   Combines a box plot with a kernel density estimation (KDE).
    *   shows the full distribution shape (thickness = density), not just summary stats.

## 3. Subplots & Customization (`03_subplots_customization.ipynb`)

Professional visualization often requires combining multiple plots or creating complex layouts.

### Key Concepts & Operations:

*   **Subplots:**
    *   `plt.subplots(nrows, ncols)`: The modern, preferred way to create layouts.
    *   Returns `fig` (figure object) and `ax` (array of axes objects).
    *   You plot onto specific axes: `ax[0,1].plot(data)`.

*   **Figure Saving:**
    *   `plt.savefig('name.png', dpi=300)`: Exports the plot.
    *   `dpi`: Dots per inch. Higher = better quality for printing.
    *   `bbox_inches='tight'`: Ensures labels aren't cut off in the saved image.

*   **Styles:**
    *   `plt.style.use('ggplot')` or `plt.style.use('seaborn')`: Instantly changes the look and feel (backgrounds, gridlines, fonts) to predefined themes, making charts look professional with zero effort.
