"""Read the simple key-value files used by the Gradle and Python tasks."""
from pathlib import Path


def properties(path):
    # The release inputs use simple key=value lines without escapes or continuations.
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    return dict(line.strip().split("=", 1) for line in lines
                if "=" in line and not line.lstrip().startswith(("#", "!")))
