#!/usr/bin/env python3
"""Least-damped poles of the baseline and one reduced-space sample.

The baseline historical sample is drawn with the GMM sample or the Sobol
sample at 95%, 85%, and 75% explained variance. The left panel is the
poles and their convex hulls. The right panel is the cumulative
distribution of frequency.
"""

import argparse
import json
import math
import re
import sys
from pathlib import Path

_SETUP = """\
From the repository root, run:

    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt

On Windows, activate with .venv\\Scripts\\activate.
"""


def _missing_packages() -> list[str]:
    missing = []
    for name in ("numpy", "scipy", "matplotlib"):
        try:
            __import__(name)
        except ModuleNotFoundError:
            missing.append(name)
    return missing


_MISSING = _missing_packages()
if _MISSING:
    names = ", ".join(_MISSING)
    print(f"Missing Python packages: {names}\n{_SETUP}", file=sys.stderr)
    raise SystemExit(1)

import matplotlib

if "--show" not in sys.argv:
    matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D
from scipy.spatial import ConvexHull
from scipy.spatial import QhullError

_SCRIPT_DIR = Path(__file__).resolve().parent
_DEFAULT_DATA = _SCRIPT_DIR.parent / "data"
_ROW_RESULTS = re.compile(r"^row(\d+)_results\.json$")
_DECODER = json.JSONDecoder()

_VARIANCES = ("0.95", "0.85", "0.75")
_DRAW_ORDER = ("0.95", "0.85", "0.75", "baseline")
_LEGEND_ORDER = ("baseline", "0.95", "0.85", "0.75")
_STYLE = {
    "baseline": {"color": "black", "linestyle": "-"},
    "0.95": {"color": "#D55E00", "linestyle": "--"},
    "0.85": {"color": "#0072B2", "linestyle": ":"},
    "0.75": {"color": "#009E73", "linestyle": "-."},
}
_PERCENT = {"0.95": "95%", "0.85": "85%", "0.75": "75%"}
_SAMPLE_TAIL = {
    1: "gmm.sample.512.seed0.ambient.clamp.offset0.05",
    2: "minmax.scaling1.2.sobol.9.seed0.ambient.clamp.offset0.05",
}
_METHOD = {1: "GMM", 2: "Sobol"}
_METHOD_SLUG = {1: "gmm", 2: "sobol"}

_FIGURE_SIZE = (11.0, 4.8)
_FIGURE_DPI = 600
_DOT_SIZE = 10.0
_BASELINE_DOT_SIZE = 6.0
_DOT_ALPHA = 0.55
_BASELINE_DOT_ALPHA = 0.2
_FILL_ALPHA = 0.22
_BASELINE_FILL_ALPHA = 0.08
_LINE_WIDTH = 1.6
_CDF_MARKERS = 10


def _scenario(text: str) -> int:
    try:
        value = int(text)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(
            "scenario must be an integer from 1 to 11"
        ) from exc
    if value < 1 or value > 11:
        raise argparse.ArgumentTypeError("scenario must be an integer from 1 to 11")
    return value


def _sampling(text: str) -> int:
    try:
        value = int(text)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(
            "sampling must be 1 (GMM) or 2 (Sobol)"
        ) from exc
    if text.strip() != str(value):
        raise argparse.ArgumentTypeError("sampling must be 1 (GMM) or 2 (Sobol)")
    if value not in (1, 2):
        raise argparse.ArgumentTypeError("sampling must be 1 (GMM) or 2 (Sobol)")
    return value


def _finite(text: str) -> float:
    try:
        value = float(text)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(
            "fl and fh must be finite floating point numbers"
        ) from exc
    if not math.isfinite(value):
        raise argparse.ArgumentTypeError(
            "fl and fh must be finite floating point numbers"
        )
    return value


def scenario_stem(scenario: int) -> str:
    """Folder stem for a scenario number. 11 is the closed case."""
    if scenario == 11:
        return "selectedClose"
    return f"selected{scenario:02d}"


def scenario_title(scenario: int) -> str:
    """Name used in the figure title."""
    if scenario == 11:
        return "Closed case"
    return f"Scenario {scenario}"


def series_label(key: str, method: str) -> str:
    """Legend text for one series."""
    if key == "baseline":
        return "Baseline"
    return f"{method}, {_PERCENT[key]}"


def modal_folders(data: Path, scenario: int, sampling: int) -> dict[str, Path]:
    """Baseline folder and the three explained-variance folders."""
    stem = scenario_stem(scenario)
    modal = data / f"{stem}.modal"
    if not modal.is_dir():
        raise FileNotFoundError(f"Folder not found: {modal}")
    tail = _SAMPLE_TAIL[sampling]
    folders = {
        "baseline": modal / f"{stem}.conventional.sequence.2048.seed0.offset0.05",
    }
    for variance in _VARIANCES:
        folders[variance] = modal / f"{stem}.pca.var{variance}.{tail}"
    missing = [path for path in folders.values() if not path.is_dir()]
    if missing:
        listed = "\n".join(str(path) for path in missing)
        raise FileNotFoundError(f"Folder not found:\n{listed}")
    return folders


def _pole_number(pole: object, key: str, path: Path) -> float:
    if not isinstance(pole, dict):
        raise ValueError(f"{path.name} has a pole that is not an object")
    value = pole.get(key)
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{path.name} has a pole without a numeric {key}")
    number = float(value)
    if not math.isfinite(number):
        raise ValueError(f"{path.name} has a non-finite pole {key}")
    return number


def select_pole(
    poles: list,
    fl: float,
    fh: float,
    path: Path,
) -> tuple[float, float] | None:
    """Rightmost pole whose imaginary part lies in ``[fl, fh]``."""
    best_real = None
    best_imag = None
    for pole in poles:
        real = _pole_number(pole, "real", path)
        imag = _pole_number(pole, "imag", path)
        if imag < fl or imag > fh:
            continue
        if (
            best_real is None
            or best_imag is None
            or real > best_real
            or (real == best_real and imag > best_imag)
        ):
            best_real = real
            best_imag = imag
    if best_real is None or best_imag is None:
        return None
    return best_real, best_imag


def _poles_hz(path: Path) -> list:
    """Read the ``poles_Hz`` array without parsing the rest of the file."""
    try:
        text = path.read_text()
    except OSError as exc:
        raise ValueError(f"cannot read results file: {path}") from exc
    marker = text.find('"poles_Hz"')
    if marker < 0:
        raise ValueError(f"results file has no poles_Hz list: {path}")
    bracket = text.find("[", marker)
    if bracket < 0:
        raise ValueError(f"results file has no poles_Hz list: {path}")
    try:
        poles, _end = _DECODER.raw_decode(text, bracket)
    except json.JSONDecodeError as exc:
        raise ValueError(f"results file is not json: {path}") from exc
    if not isinstance(poles, list):
        raise ValueError(f"results file has no poles_Hz list: {path}")
    return poles


def load_poles(folder: Path, fl: float, fh: float, label: str) -> np.ndarray:
    """One rightmost in-band pole per results file. Missing runs are omitted."""
    files = [path for path in folder.iterdir() if _ROW_RESULTS.match(path.name)]
    if not files:
        raise ValueError(f"no modal results in {folder}")
    files.sort(key=lambda path: int(_ROW_RESULTS.match(path.name).group(1)))
    chosen: list[tuple[float, float]] = []
    total = len(files)
    band = f"[{format(fl, 'g')}, {format(fh, 'g')}]"
    for count, path in enumerate(files, start=1):
        picked = select_pole(_poles_hz(path), fl, fh, path)
        if picked is not None:
            chosen.append(picked)
        if count == total or count % 512 == 0:
            print(
                f"{label}: read {count} of {total} result files",
                file=sys.stderr,
            )
    noun = "pole" if len(chosen) == 1 else "poles"
    print(
        f"{label}: {total} result files, {len(chosen)} {noun} in {band} Hz",
        file=sys.stderr,
    )
    if not chosen:
        raise ValueError(f"no poles in {band} Hz in {folder}")
    return np.asarray(chosen, dtype=np.float64)


def bounding_outline(poles: np.ndarray) -> np.ndarray:
    """Convex-hull vertices. A polygon repeats its first vertex."""
    unique = np.unique(np.asarray(poles, dtype=np.float64), axis=0)
    if unique.shape[0] <= 2:
        order = np.lexsort((unique[:, 1], unique[:, 0]))
        return unique[order]
    try:
        hull = ConvexHull(unique)
    except QhullError:
        order = np.lexsort((unique[:, 1], unique[:, 0]))
        ordered = unique[order]
        return ordered[[0, -1]]
    vertices = hull.vertices
    return np.vstack([unique[vertices], unique[vertices[0]]])


def empirical_cdf(frequencies: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Sorted frequencies and the cumulative proportion ``k / count``."""
    ordered = np.sort(np.asarray(frequencies, dtype=np.float64))
    count = int(ordered.shape[0])
    cumulative = np.arange(1, count + 1, dtype=np.float64) / count
    return ordered, cumulative


def _padded_limits(values: np.ndarray) -> tuple[float, float]:
    low = float(np.min(values))
    high = float(np.max(values))
    span = high - low
    if span == 0.0:
        pad = 1.0 if low == 0.0 else 0.05 * abs(low)
    else:
        pad = 0.05 * span
    return low - pad, high + pad


def _legend_handles(method: str) -> list[Line2D]:
    handles = []
    for key in _LEGEND_ORDER:
        style = _STYLE[key]
        handles.append(
            Line2D(
                [0],
                [0],
                color=style["color"],
                linestyle=style["linestyle"],
                linewidth=_LINE_WIDTH,
                marker="o",
                markersize=5,
                markerfacecolor=style["color"],
                markeredgecolor=style["color"],
                label=series_label(key, method),
            )
        )
    return handles


def _draw_poles(axis: plt.Axes, groups: dict[str, np.ndarray]) -> None:
    outlines = {key: bounding_outline(groups[key]) for key in _DRAW_ORDER}
    for key in _DRAW_ORDER:
        outline = outlines[key]
        if outline.shape[0] < 4:
            continue
        style = _STYLE[key]
        axis.fill(
            outline[:, 0],
            outline[:, 1],
            facecolor=style["color"],
            edgecolor="none",
            alpha=_BASELINE_FILL_ALPHA if key == "baseline" else _FILL_ALPHA,
            zorder=2,
        )
    for key in _DRAW_ORDER:
        axis.scatter(
            groups[key][:, 0],
            groups[key][:, 1],
            c=_STYLE[key]["color"],
            s=_BASELINE_DOT_SIZE if key == "baseline" else _DOT_SIZE,
            alpha=_BASELINE_DOT_ALPHA if key == "baseline" else _DOT_ALPHA,
            linewidths=0,
            zorder=3,
        )
    for key in _DRAW_ORDER:
        outline = outlines[key]
        if outline.shape[0] < 2:
            continue
        style = _STYLE[key]
        axis.plot(
            outline[:, 0],
            outline[:, 1],
            color=style["color"],
            linestyle=style["linestyle"],
            linewidth=_LINE_WIDTH,
            solid_capstyle="round",
            zorder=4,
        )
    cloud = np.vstack([groups[key] for key in _DRAW_ORDER])
    axis.set_xlim(*_padded_limits(cloud[:, 0]))
    axis.set_ylim(*_padded_limits(cloud[:, 1]))
    axis.set_xlabel("Real part (Hz)")
    axis.set_ylabel("Frequency (Hz)")
    axis.grid(True, color="#dddddd", linewidth=0.6)
    axis.set_axisbelow(True)


def _draw_cdf(axis: plt.Axes, groups: dict[str, np.ndarray]) -> None:
    observed = []
    for key in _DRAW_ORDER:
        frequencies, cumulative = empirical_cdf(groups[key][:, 1])
        style = _STYLE[key]
        marker = None
        markevery = None
        if key == "baseline":
            marker = "^"
            stride = max(1, int(frequencies.shape[0]) // _CDF_MARKERS)
            markevery = (stride // 2, stride)
        axis.step(
            frequencies,
            cumulative,
            where="post",
            color=style["color"],
            linestyle=style["linestyle"],
            linewidth=_LINE_WIDTH,
            marker=marker,
            markevery=markevery,
            markersize=5,
        )
        observed.append(frequencies)
    axis.set_xlim(*_padded_limits(np.concatenate(observed)))
    axis.set_ylim(0.0, 1.0)
    axis.set_xlabel("Frequency (Hz)")
    axis.set_ylabel("Cumulative distribution")
    axis.grid(True, color="#dddddd", linewidth=0.6)
    axis.set_axisbelow(True)


def draw_figure(
    groups: dict[str, np.ndarray],
    scenario: int,
    sampling: int,
    fl: float,
    fh: float,
) -> plt.Figure:
    """Two panels: pole clouds with convex hulls, and the frequency CDF."""
    method = _METHOD[sampling]
    fig, (pole_axis, cdf_axis) = plt.subplots(
        1,
        2,
        figsize=_FIGURE_SIZE,
        dpi=100,
        layout="constrained",
    )
    fig.patch.set_facecolor("white")
    pole_axis.set_facecolor("white")
    cdf_axis.set_facecolor("white")
    _draw_poles(pole_axis, groups)
    _draw_cdf(cdf_axis, groups)
    band = f"[{format(fl, 'g')}, {format(fh, 'g')}] Hz"
    fig.suptitle(f"{scenario_title(scenario)}, {method}, band {band}")
    fig.legend(
        handles=_legend_handles(method),
        loc="outside lower center",
        ncol=4,
        frameon=True,
        fontsize=9,
    )
    return fig


def output_path(scenario: int, sampling: int, fl: float, fh: float) -> Path:
    """Default PNG path under ``plot-script/output``."""
    name = (
        f"scenario{scenario}-{_METHOD_SLUG[sampling]}-"
        f"fl{format(fl, 'g')}-fh{format(fh, 'g')}.png"
    )
    return _SCRIPT_DIR / "output" / name


def plot_poles(
    scenario: int,
    sampling: int,
    fl: float,
    fh: float,
    data: Path,
    destination: Path,
    show: bool,
) -> Path:
    """Read the four modal folders, write the PNG, and return its path."""
    if fl > fh:
        raise ValueError(f"fl must be less than or equal to fh, got {fl} and {fh}")
    if not data.is_dir():
        raise FileNotFoundError(f"Folder not found: {data}")
    folders = modal_folders(data, scenario, sampling)
    method = _METHOD[sampling]
    groups = {
        key: load_poles(folder, fl, fh, series_label(key, method))
        for key, folder in folders.items()
    }
    figure = draw_figure(groups, scenario, sampling, fl, fh)
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary = destination.with_name(destination.name + ".tmp")
    try:
        figure.savefig(temporary, format="png", dpi=_FIGURE_DPI, facecolor="white")
        temporary.replace(destination)
    except Exception:
        temporary.unlink(missing_ok=True)
        plt.close(figure)
        raise
    print(destination)
    if show:
        plt.show()
    plt.close(figure)
    return destination


def main() -> None:
    parser = argparse.ArgumentParser(
        description=(
            "Plot the least-damped pole in [fl, fh] Hz for the baseline and "
            "for the GMM or Sobol sample at 95%, 85%, and 75% explained "
            "variance. The left panel draws the poles and their convex hulls. "
            "The right panel draws the cumulative distribution of frequency."
        )
    )
    parser.add_argument(
        "scenario",
        type=_scenario,
        help="Scenario number, 1 to 10, or 11 for the closed case",
    )
    parser.add_argument(
        "sampling",
        type=_sampling,
        help="1 for GMM, 2 for Sobol",
    )
    parser.add_argument("fl", type=_finite, help="Lower frequency bound, in Hz")
    parser.add_argument("fh", type=_finite, help="Upper frequency bound, in Hz")
    parser.add_argument(
        "--data",
        type=Path,
        default=None,
        help="Data directory (default: ../data next to this script)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=None,
        help="PNG path (default: plot-script/output/scenario<id>-<method>-fl<fl>-fh<fh>.png)",
    )
    parser.add_argument(
        "--show",
        action="store_true",
        help="Open the figure window after the PNG is written",
    )
    args = parser.parse_args()
    data = _DEFAULT_DATA if args.data is None else args.data
    destination = (
        output_path(args.scenario, args.sampling, args.fl, args.fh)
        if args.output is None
        else args.output
    )
    try:
        plot_poles(
            args.scenario,
            args.sampling,
            args.fl,
            args.fh,
            data,
            destination,
            args.show,
        )
    except (OSError, ValueError, FileNotFoundError) as error:
        print(f"Error: {error}", file=sys.stderr)
        raise SystemExit(1) from error


if __name__ == "__main__":
    main()
