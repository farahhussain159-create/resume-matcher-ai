import hashlib
import subprocess
import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_DIR / "data" / "synthetic"


def get_hashes():
    return {
        file.name: hashlib.sha256(file.read_bytes()).hexdigest()
        for file in sorted(DATA_DIR.glob("*.jsonl"))
    }


def test_data_is_reproducible():
    script = PROJECT_DIR / "src" / "matcher" / "data_gen.py"

    subprocess.run(
        [sys.executable, str(script)],
        check=True
    )
    first_run = get_hashes()

    subprocess.run(
        [sys.executable, str(script)],
        check=True
    )
    second_run = get_hashes()

    assert first_run == second_run