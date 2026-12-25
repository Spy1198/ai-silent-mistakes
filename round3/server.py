"""Start sktime-mcp. With CHECKS=on, loading a file also reports what checks.py finds."""
import os

import sktime_mcp.server as server
from checks import run_checks
from sktime_mcp.runtime.executor import get_executor

original_load = server.load_data_source_tool


def load_with_checks(config, run_async=False):
    result = original_load(config, run_async)
    handle = result.get("data_handle")
    if handle:
        y = get_executor()._data_handles[handle]["y"].squeeze()
        result["validation"]["warnings"].extend(run_checks(y))
    return result


if os.environ.get("CHECKS") == "on":
    server.load_data_source_tool = load_with_checks

if __name__ == "__main__":
    server.main()
