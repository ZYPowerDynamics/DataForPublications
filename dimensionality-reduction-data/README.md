# Modal data for operating-point space reduction

This repository opens the modal-analysis data for the paper *Data-Driven Operating-Point Space Reduction for Small-Signal Stability Analysis in Large-Scale Complex Power Systems*.

Scenarios 1–10 and the closed case each contain a historical baseline of 2048 runs and two reduced-space samples of 512 runs: a Gaussian mixture (GMM) sample and a scrambled Sobol sample. Each sample is evaluated at 95%, 85%, and 75% explained variance. `plot-script/plot_poles.py` compares the baseline with one of those samples. All three variance levels are drawn on the same axes.

## Data layout

Scenario folders live under `data/`. Scenarios 1–10 use `selected01` through `selected10`. The closed case uses `selectedClose`.

Each scenario has a modal directory. For `selected01` the seven run folders are:

```text
data/selected01.modal/
  selected01.conventional.sequence.2048.seed0.offset0.05/
  selected01.pca.var0.95.gmm.sample.512.seed0.ambient.clamp.offset0.05/
  selected01.pca.var0.85.gmm.sample.512.seed0.ambient.clamp.offset0.05/
  selected01.pca.var0.75.gmm.sample.512.seed0.ambient.clamp.offset0.05/
  selected01.pca.var0.95.minmax.scaling1.2.sobol.9.seed0.ambient.clamp.offset0.05/
  selected01.pca.var0.85.minmax.scaling1.2.sobol.9.seed0.ambient.clamp.offset0.05/
  selected01.pca.var0.75.minmax.scaling1.2.sobol.9.seed0.ambient.clamp.offset0.05/
```

The other scenarios use the same pattern with their own stem. A finished run is `row<N>_results.json`. The poles are the `poles_Hz` list. Each pole has `real` and `imag` in Hz. A run with no results file is omitted from the figure, and the script prints how many poles were kept.

Files beside a modal directory, when present, are the operating-point arrays, PCA summaries, and coordinate tables for that scenario.

## Setup

Python 3.10 or newer is required. From the repository root:

```text
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

On Windows, activate the environment with `.venv\Scripts\activate`.

The packages are NumPy, SciPy, and Matplotlib. Their lower bounds are in `requirements.txt`.

## Plot the comparison

From the repository root, with the environment activated:

```text
python plot-script/plot_poles.py SCENARIO SAMPLING FL FH
```

| Argument | Meaning |
| --- | --- |
| `SCENARIO` | `1` to `10` for scenarios 1–10, `11` for the closed case |
| `SAMPLING` | `1` for GMM, `2` for Sobol |
| `FL`, `FH` | Frequency band in Hz, with `FL` less than or equal to `FH` |

The two bands used in the paper are `[10, 59.9]` Hz and `[60.1, 150]` Hz.

```text
python plot-script/plot_poles.py 1 1 10 59.9
python plot-script/plot_poles.py 11 2 60.1 150
```

`--data` selects a data directory. The default is `data/` in this repository. `--output` selects the PNG path. `--show` opens the figure window after the file is written.

The PNG is written to `plot-script/output/`. That directory is listed in `.gitignore`. The default file name has the form `scenario1-gmm-fl10-fh59.9.png`. The script prints the path it wrote.

## What the figure shows

Inside the band, each run keeps one pole: the pole with the largest real part. That is the least-damped pole. If two poles share that real part, the pole with the larger imaginary part is kept. The imaginary part is the oscillation frequency.

The left panel plots those poles in the plane of real part and frequency. The closed curve around each cloud is the convex hull, the smallest convex set that contains every retained pole. The right panel is the cumulative distribution of those frequencies. The curves are the distributions themselves.

Four series share each pair of axes:

| Series | Line |
| --- | --- |
| Baseline | solid black, with circle markers on the pole panel and triangle markers on the cumulative distribution |
| 95% explained variance | dashed orange |
| 85% explained variance | dotted blue |
| 75% explained variance | dash-dot green |

The baseline is the historical sample. It does not depend on the explained variance. The three colored series are the GMM sample or the Sobol sample reconstructed from that many principal components.
