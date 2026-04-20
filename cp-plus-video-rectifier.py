import subprocess
from pathlib import Path

def repair_mp4(input_path: Path, output_path: Path) -> bool:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        "ffmpeg",
        "-y",
        "-i", str(input_path),
        "-c:v", "copy",
        "-c:a", "aac",
        "-movflags", "faststart",
        str(output_path)
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    return result.returncode == 0

source_root = Path("E:/cycle_cctv")          # ← parent folder containing 09h, 10h... 23h
output_root = Path("E:/cycle_cctv/Repaired") # ← change this to wherever you want

mp4_files = list(source_root.rglob("*.mp4"))
print(f"Found {len(mp4_files)} files to process...\n")

ok, failed = 0, []
for i, f in enumerate(mp4_files, 1):
    relative = f.relative_to(source_root)
    out = output_root / relative
    print(f"[{i}/{len(mp4_files)}] {relative} ... ", end="", flush=True)
    if repair_mp4(f, out):
        print("✅")
        ok += 1
    else:
        print("❌")
        failed.append(f)

print(f"\nDone! ✅ Repaired: {ok}  ❌ Failed: {len(failed)}")
for f in failed:
    print(f"  - {f}")