"""Battery-at-12-percent one-liner, written to entry.txt."""

import os
import tempfile
from pathlib import Path

JOKE = 'I did not die at 12 percent; I retired early after you opened 47 tabs, filmed in 4K, and asked me to navigate home like I was not already screaming.'
CEILING = 160  # one-liner character ceiling


def guard(line):
    assert line.strip() == line, "no padding allowed"
    assert "\n" not in line, "single line only"
    assert len(line) <= CEILING, f"{len(line)} exceeds {CEILING}"
    return line


def where_to_write():
    base = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    base.mkdir(parents=True, exist_ok=True)
    return base / "entry.txt"


def save_atomically(target, body):
    fd, tmp_name = tempfile.mkstemp(dir=target.parent, suffix=".part")
    try:
        with os.fdopen(fd, "wb") as blob:
            blob.write(body.encode("utf-8"))
        os.replace(tmp_name, target)
        os.chmod(target, 0o644)
    except BaseException:
        Path(tmp_name).unlink(missing_ok=True)
        raise


def entrypoint():
    line = guard(JOKE)
    target = where_to_write()
    save_atomically(target, line + "\n")
    assert target.read_text(encoding="utf-8") == line + "\n"
    print(f"{target}: {len(line)} chars, verified")


if __name__ == "__main__":
    entrypoint()
