# GOLDS-UFSC orbital decay simulations

These 30 General Mission Analysis Tool (GMAT) simulations track the altitude of GOLDS-UFSC as atmospheric drag causes its orbit to decay. Each case starts on 13 March 2027 at 12:00 UTC in a near-circular orbit with a semimajor axis of 6,928.137 km and an inclination of 97.593°. The force model includes EGM96 Earth gravity, solar radiation pressure, and atmospheric drag calculated with NRLMSISE-00.

| Group | Cases | What varies |
| --- | --- | --- |
| [A](A/) | A01–A06 | Runge–Kutta 8(9) integrator accuracy, from `1e-11` to `1e-6`, under fixed space weather. A06 also uses a 300-second initial step. The other five use 600 seconds. |
| [B](B/) | B01–B15 | Constant space weather. Each solar flux level (F107 = F107A = 70, 100, 150, 200, or 250 sfu) is paired with each geomagnetic index (Kp = 1, 3, or 5). |
| [C](C/) | C01–C09 | Schatten solar activity forecasts. Each forecast level (−2σ, nominal, or +2σ) is paired with early, nominal, or late solar-cycle timing. |

Each case records the initial altitude and then samples once per simulated day, with a final sample if the spacecraft reaches 200 km between daily samples. The time limit is 9,125 days, except for C01 and C02, which allow 14,600 days. A report that ends at the time limit above 200 km gives a lower bound on the time to reach that altitude.

## Dependencies

- **Simulation:** GMAT R2026a with `GmatConsole` and its data files, including `EGM96.cof`. Group C also uses `SpaceWeather-All-v1.2.txt` for historical space weather and `SchattenPredict.txt` for forecasts.
- **Batch runs:** Bash 4 or later, `grep`, and GNU `date` for millisecond timing.
- **Plots:** Python 3, NumPy, and Matplotlib 3.6 or later. To install the plotting dependencies in a virtual environment, run the following commands from this directory.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install numpy 'matplotlib>=3.6'
```

## Run the simulations

1. In each group runner you plan to use, set the `gmat` variable to the absolute path of your installed `GmatConsole` executable.
2. In each case you plan to run, set `DailyReport.Filename` to the absolute path of the results file inside that case directory. For example, in `B/B01/b01.script`, change `/home/gabriel/b01-results.txt` to the full path of `B/B01/b01-results.txt` in your checkout. The plotting scripts read reports from those case directories. Rerunning a case overwrites its configured report.
3. From this directory, run the command for the group you want.

```bash
bash A/run_group_a.sh
bash B/run_group_b.sh
bash C/run_group_c.sh
```

Each runner processes cases in sequence and writes the console output to a log beside each script (for example, `B/B01/b01.log`). It continues after a failed case and returns a nonzero exit status if any case failed.

To run a single case directly after configuring its report path, substitute your local executable path in this command.

```bash
/path/to/GmatConsole --run "$PWD/B/B01/b01.script"
```

## Reports and plots

Each `*-results.txt` report contains two whitespace-separated columns, `Day` (elapsed simulation time in days) and `GOLDSUFSC.Earth.Altitude` (altitude in km). To plot the available group B and C reports, run these commands from this directory. You can use the included reports without running GMAT.

```bash
python3 plot_group_b.py
python3 plot_group_c.py
```

The scripts write `group_b.png` and `group_c.png` in this directory. Use `-o PATH` to choose another output file. Each plot lists the cases in its legend. If a report is missing, the script prints the case ID and plots the available cases. The included group B reports omit B03 and B04.

## License

This directory includes the [GNU Lesser General Public License, version 3](LICENSE). The Python plotting scripts explicitly permit version 3 or any later version (`LGPL-3.0-or-later`). The repository root also contains a [Creative Commons Attribution-ShareAlike 4.0 International license](../LICENSE).
