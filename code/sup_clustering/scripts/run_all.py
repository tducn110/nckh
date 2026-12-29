"""Run all reproduction, proof verification, and image segmentation scripts in order."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = [
    ROOT / "src" / "sup.py",
    ROOT / "src" / "baselines.py",
    ROOT / "scripts" / "01_example1_multiscale_r.py",
    ROOT / "scripts" / "02_example2_noise_benchmark.py",
    ROOT / "scripts" / "03_proof_convergence_viz.py",
    ROOT / "scripts" / "04_section5_image_segmentation.py",
]


def main() -> None:
    for script in SCRIPTS:
        print(f"\n=== Running {script.relative_to(ROOT)} ===")
        subprocess.run([sys.executable, str(script)], cwd=ROOT, check=True)
    print("\nAll SUP study scripts completed successfully.")


if __name__ == "__main__":
    main()
