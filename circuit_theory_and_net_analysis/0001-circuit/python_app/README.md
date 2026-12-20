# Python app

## Format/Lint code
```shell
uv tool run ruff format
uv tool run ruff check --fix
```

## Run
```bash
uv sync
source .venv/bin/activate
input_filepath=$APP_TMP_DIR/0001-circuit-net.xml
uv run python -m debugpy --listen 5678 --wait-for-client -m src.python_app.main $input_filepath
```
```bash
uv run python -m src.python_app.main $input_filepath
```

## Graph theory
### Connectivity & Connected Components (DFS, BFS, Union-Find)
**Circuit problems**
- _Which components or nets are completely disconnected from the rest of the schematic?_ -> Connected components via DFS, BFS, or Union-Find

#### DFS
Start from the battery BT1
```bash
uv run python -m src.python_app.main --cc-dfs $input_filepath
```
Start from the resistor R1
```bash
uv run python -m src.python_app.main --cc-dfs --start-vertex=R1 $input_filepath
```

#### BFS
Start from the battery BT1
```bash
uv run python -m src.python_app.main --cc-bfs $input_filepath
```
Start from the resistor R1
```bash
uv run python -m src.python_app.main --cc-bfs --start-vertex=R1 $input_filepath
```
