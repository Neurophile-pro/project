import subprocess
from pathlib import Path

OBJECTS_FILE = "objects.txt"
OUTPUT_ROOT = Path("outputs/individual_assets")

OUTPUT_ROOT.mkdir(parents=True, exist_ok=True)

with open(OBJECTS_FILE, "r") as f:
    factories = [line.strip() for line in f if line.strip()]

print(f"Found {len(factories)} factories")

for factory in factories:
    out_dir = OUTPUT_ROOT / factory
    out_dir.mkdir(parents=True, exist_ok=True)

    cmd = [
        "python",
        "-m",
        "infinigen_examples.generate_individual_assets",
        "--output_folder",
        str(out_dir),
        "-f",
        factory,
        "--save_blend",
    ]

    print(f"\n=== Generating {factory} ===")
    try:
        subprocess.run(cmd, check=True)
    except subprocess.CalledProcessError:
        print(f"[WARNING] Failed to generate {factory}, skipping.")
