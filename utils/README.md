# Various utilities

## Format/Lint code
```shell
uv tool run ruff format
uv tool run ruff check --fix
```

## Run
```bash
uv sync
source .venv/bin/activate
uv run python -m src.utils.analyze_rigol_waveform -o rigol_waveform.png ../data/hw-experiments/20261221_2215-RigolDS0-0002-circuit-expt-no-1.csv
```
