# Execution and recovery

The main series is launched with python launch_main.py. Run only one launcher at a time. Its workers have disjoint deterministic ID shards. Each completed world contains all of its prescribed arm checkpoints and a SHA-256 sidecar. Before any resume, verify MAIN_FREEZE.sha256, the frozen source manifest and each extant result/sidecar via python progress.py. If an output exists without a sidecar, or a worker recorded FAILURE, preserve it and investigate. No part of the series is released by counting partially written files.

finish_main.py waits for 8,000 integrity checkpoints, performs paired analysis, writes the reports, tests the predeclared replay subset in a fresh unpack and builds the final archive. The recorded finalizer PID is diagnostic only. STATUS.txt is the release status. The manuscript and historical releases are outside this directory.

The frozen pilot engine's summaries preserve cumulative extraction and Ph draw, terminal stocks, and sparse dense stock paths. Stock-time integrals and any non-exported operation traces can be inferred or independently replayed where identifiable; do not present a full-panel stock-time series as directly captured if it is not present in the records.
