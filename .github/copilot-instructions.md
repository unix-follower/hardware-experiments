# Copilot instructions

Personal electronics/hardware experiments: Arduino sketches, KiCad designs, and circuit-theory analysis programs. No repo-wide build; each experiment is self-contained.

## Layout & architecture

- `arduino/<topic>/<experiment>/` — one `.ino` sketch per folder (named after the folder, required by Arduino) plus a `README.md` with components list and references (photos in `assets/`). Some experiments include a KiCad project (`.kicad_sch/.kicad_pcb/.kicad_pro`) in the same folder or in a `*_arduino_uno/` subfolder.
- `circuit_theory_and_net_analysis/NNNN-circuit/` — a KiCad schematic plus a README documenting the experiment (components, Ohm's-law/power math in LaTeX, measured results, graph-theory notes).
  - `0001-circuit` contains the same circuit-graph analysis implemented in parallel in `cpp_app/` (CMake + vcpkg + ctest), `java_app/` (Gradle), `python_app/` (uv), and `ts_app/` (Vite + TypeScript). The input is the netlist XML exported from KiCad (components → nodes, nets → edges); `0001-circuit.dot` is the Graphviz view.
- `java-config/` — shared Checkstyle and PMD rulesets referenced by `java_app/build.gradle` (`../../../java-config/...`).
- `data/out/` — generated artifacts (netlist XML, SVG). `data/assets/` — shared assets.

## Workflow / commands

Run from the repo root first (README setup):
```shell
alias kicad-cli='/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli'
mkdir -p data/out; export REPO_ROOT=$(pwd); export DATA_DIR=$REPO_ROOT/data
cd circuit_theory_and_net_analysis/0001-circuit/
```
- Export netlist (input for all analysis apps):
  `kicad-cli sch export netlist --format kicadxml --output $DATA_DIR/out/circuit_theory_and_net_analysis/0001-circuit-net.xml 0001-circuit.kicad_sch`
- Graphviz: `dot -Tsvg 0001-circuit.dot -o $DATA_DIR/out/circuit_theory_and_net_analysis/0001-circuit.svg`

Per app (in `0001-circuit/`):
- **C++** (`cpp_app/`): `./build.sh build` (clean full build + tests), `./build.sh rebuild`, `./build.sh test`. Single test: `ctest --preset=vcpkg -R <name> --output-on-failure`. Run: `build/src/circuit1_analysis_app`. Format: `git ls-files '*.cpp' '*.hpp' | xargs clang-format -i`.
- **Python** (`python_app/`): `uv sync`; run `uv run python -m src.python_app.main $DATA_DIR/out/circuit_theory_and_net_analysis/0001-circuit-net.xml`. Format/lint: `uv tool run ruff format` / `uv tool run ruff check --fix`.
- **TypeScript** (`ts_app/`): `npm run dev | build | lint | check-format | format`.
- **Java** (`java_app/`): Gradle with `application`, `pmd`, `checkstyle` plugins (main class `org.example.hardware.experiments.Circuit1AnalysisApp`); use `gradle run`, `gradle check`.

Arduino sketches are compiled/uploaded via Arduino IDE/CLI (no scripts in repo).

## Conventions

- `.editorconfig`: UTF-8, LF, 4-space indent, 120 max line length.
- New experiment = new folder with README (components, references) alongside the sketch/KiCad files; circuit READMEs record the math and observed results.
- KiCad backups, autosaves, lock files, `*.kicad_prl`, and manufacturing outputs (gerbers, drill, csv, `fab/`) are gitignored — don't commit them.
