# log_util.py
# Simple timestamped logger. Modernised 2026.

import time

_log_lines: list[str] = []   # module-level buffer; cleared after each flush


def log(message: str) -> None:
    """Append a timestamped line to the buffer and print it."""
    stamp = time.strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{stamp}] {message}"
    _log_lines.append(line)
    print(line)


def flush_log(path: str) -> None:
    """Write all buffered lines to the log file, then clear the buffer."""
    with open(path, "a") as f:
        for line in _log_lines:
            f.write(line + "\n")
    _log_lines.clear()
