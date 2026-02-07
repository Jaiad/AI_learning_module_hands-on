# Matplotlib Interview Preparation

Visualization interviews usually check if you know *when* to use specific plots and if you can customize them programmatically.

## 1. Conceptual Questions

**Q: When would you use a Histogram vs. a Bar Chart?**
**A:**
*   **Histogram**: Used for *quantitative/continuous* data (e.g., "Distribution of Ages"). It groups numbers into ranges (bins). The order of bins matters (numerical).
*   **Bar Chart**: Used for *categorical* data (e.g., "Sales by Month"). Valid comparisons between distinct groups. The order of bars is arbitrary (unless sorted by value).

**Q: What is the hierarchy of Matplotlib objects?**
**A:**
1.  **Figure**: The top-level container (the window).
2.  **Axes**: The actual plot (the area with x/y axes, lines, labels). A Figure can contain multiple Axes.
3.  **Axis**: The number lines (x-axis, y-axis) that handle limits and ticks.

**Q: How do you fix overlapping labels in a dense plot?**
**A:**
*   Use `plt.tight_layout()` usually fixes layout issues automatically.
*   Rotate labels: `plt.xticks(rotation=45)`.
*   Increase figure size: `plt.figure(figsize=(10, 6))`.

## 2. Coding Scenarios

**Scenario 1: Subplots**
*Problem:* Create a figure with 2 plots side-by-side. Left = Line, Right = Scatter.
*Solution:*
```python
fig, ax = plt.subplots(1, 2, figsize=(10, 5))
ax[0].plot(x, y)
ax[0].set_title("Line Plot")
ax[1].scatter(x, y)
ax[1].set_title("Scatter Plot")
plt.show()
```

**Scenario 2: Saving Images**
*Problem:* Your saved image has the axis labels cut off.
*Solution:*
```python
plt.savefig('my_plot.png', bbox_inches='tight')
```

## 3. "Gotchas" (Tricky Points)

*   **State-based vs OO Interface**: Matplotlib has two ways to code:
    1.  `plt.plot()` (State-based, like MATLAB). Easy for simple plots.
    2.  `fig, ax = plt.subplots(); ax.plot()` (Object-Oriented). **Preferred** for complex scripts because it's explicit which plot you are modifying.
*   **Color Maps**: When plotting heatmaps, choose 'sequential' (light to dark) for magnitude, but 'diverging' (Red-White-Blue) if there is a meaningful zero point (like profit/loss).
