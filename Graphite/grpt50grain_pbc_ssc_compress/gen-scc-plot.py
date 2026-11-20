#!/usr/bin/env python3

import os
import re
import sys
import numpy as np

# Colors of the curves: the first slots of a validated categorical palette (blue, orange,
# aqua), assigned in this fixed order; each series also has its own marker.
SERIES_COLORS = ["#2a78d6", "#eb6834", "#1baf7a"]
SERIES_MARKERS = ["o", "s", "^"]

# Stress and strain components of FEPX's 6-vectors (order 11 22 33 23 13 12, conventions.md).
COMPONENT_INDEX = {"11": 0, "22": 1, "33": 2, "23": 3, "13": 4, "12": 5}


def new_figure(num_panels):
    """Return a Matplotlib figure and its axes, in the pages' style.

    num_panels  1 or 2 panels side by side (int)
    """
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.size": 10, "axes.spines.top": False,
                         "axes.spines.right": False, "axes.grid": True,
                         "grid.color": "#dddddd", "grid.linewidth": 0.6,
                         "lines.linewidth": 2.0, "lines.markersize": 5,
                         "legend.frameon": False})
    figure, axes = plt.subplots(1, num_panels, figsize=(4.2 * num_panels, 3.4),
                                constrained_layout=True)
    return figure, np.atleast_1d(axes)


def save_figure(figure, out_dir, name):
    """Write a figure as <out_dir>/<name>.png (150 dpi) and close it."""
    import matplotlib.pyplot as plt
    figure.savefig(os.path.join(out_dir, name + ".png"), dpi=150)
    plt.close(figure)


def plot_series(axis, x_values, y_values, slot, label=None, step_ends=False):
    """Draw one series in the color and marker of its slot.

    axis      the Matplotlib axes
    x_values, y_values  the series (1D float arrays)
    slot      the series' slot, 0, 1 or 2 (fixed order: color and marker) (int)
    label     the legend label (str or None)
    step_ends values at the ends of the steps only (bool): markers joined by a thin dotted line,
              which is not the path between them; otherwise a solid line through every value
    """
    if step_ends:
        axis.plot(x_values, y_values, color=SERIES_COLORS[slot], marker=SERIES_MARKERS[slot],
                  markersize=7, linestyle=":", linewidth=1.2, label=label)
    else:
        axis.plot(x_values, y_values, color=SERIES_COLORS[slot], marker=SERIES_MARKERS[slot],
                  label=label)


def plot_case(case, out_dir, sim_dirs):
    """Plot the stress-strain curves

    out_dir   the directory of the PNG files (str)
    sim_dirs  the simulation directories the stress-strain curves
    """
    os.makedirs(out_dir, exist_ok=True)
    sim_dir = sim_dirs[0]
    # The macroscopic stress 33 against the macroscopic strain Fbar_33 - 1, per increment.
    macro = np.atleast_2d(np.loadtxt(os.path.join(sim_dir, "results", "macro"),
                                         comments="%"))
    figure, axes = new_figure(1)
    strain_33 = macro[:, 3 + 8] - 1.0
    stress = macro[:, 3 + 9 + 9:]
    for slot, component in enumerate(["11", "22", "33"]):
        plot_series(axes[0], 100.0 * strain_33, stress[:, COMPONENT_INDEX[component]], slot, component)
    axes[0].set_xlabel("Macroscopic strain 33 [%]")
    axes[0].set_ylabel("Macroscopic stress [MPa]")
    axes[0].legend()
    save_figure(figure, out_dir, "stress-strain")



def main(arguments):
    plot_case(arguments[1], arguments[2], arguments[3:])


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
