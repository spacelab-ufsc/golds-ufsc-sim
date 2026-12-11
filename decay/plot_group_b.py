#
# plot_group_b.py
#
# Copyright The PLyRWAN Contributors.
#
# This file is part of PLyRWAN library.
#
# PLyRWAN library is free software: you can redistribute it and/or modify
# it under the terms of the GNU Lesser General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# PLyRWAN library is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# GNU Lesser General Public License for more details.
#
# You should have received a copy of the GNU Lesser General Public License
# along with PLyRWAN library. If not, see <http://www.gnu.org/licenses/>.
#
#

"""Compare orbital altitude across the Group B space weather scenarios."""

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

SIM = Path(__file__).resolve().parent
FLUX_LEVELS = (70, 100, 150, 200, 250)
KP_LINE_STYLES = {1: "-", 3: "--", 5: ":"}
COLORS = plt.get_cmap("tab20").colors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("-o", "--output", type=Path, default=SIM / "group_b.png",
                        help="Output file (default: group_b.png)")
    args = parser.parse_args()

    fig, ax = plt.subplots(figsize=(11, 6), layout="constrained")
    missing_cases = []
    for i, flux in enumerate(FLUX_LEVELS):
        for j, (kp, line_style) in enumerate(KP_LINE_STYLES.items()):
            index = i * len(KP_LINE_STYLES) + j
            case = f"B{index + 1:02d}"
            report_path = SIM / "B" / case / f"{case.lower()}-results.txt"
            if not report_path.is_file():
                missing_cases.append(case)
                continue
            with report_path.open(encoding="utf-8") as report:
                header = report.readline().split()
                columns = [header.index(c) for c in ("Day", "GOLDSUFSC.Earth.Altitude")]
                days, altitude = np.loadtxt(report, usecols=columns, unpack=True, ndmin=2)
            ax.plot(days, altitude, color=COLORS[index], linestyle=line_style, linewidth=1,
                    label=f"{case} · {flux} · {kp}")

    if not ax.lines:
        parser.exit(1, "No reports found in B.\n")
    if missing_cases:
        warning = "Missing reports: " + ", ".join(missing_cases)
        print(warning)
        fig.suptitle(warning, fontsize=10)
    ax.set(xlabel="Elapsed time (days)", ylabel="Altitude (km)")
    ax.grid(linestyle=":", alpha=0.4)
    ax.legend(title="Case · F107 = F107A (sfu) · Kp", loc="lower right",
              ncol=2, fontsize=8)
    fig.savefig(args.output, dpi=200)
    plt.close(fig)


if __name__ == "__main__":
    main()
