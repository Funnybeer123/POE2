"""Install the filter and optionally copy a local SCR voice pack. Close PoE 2 first."""
import argparse
from datetime import datetime
from pathlib import Path
import re
import shutil
import tempfile

source = Path(__file__).with_name("StarCraft-Endgame-1.0.1a.filter")


def install(folder, voices, select):
    config = folder / "poe2_production_Config.ini"
    if not config.is_file():
        raise SystemExit("Choose the Path of Exile 2 folder containing poe2_production_Config.ini")
    files = {folder / source.name: source}
    if voices:
        names = set(re.findall(r'CustomAlertSoundOptional "(SC101_[a-z]+_0[123]\.mp3)"', source.read_text(encoding="utf-8")))
        if len(names) != 24:
            raise SystemExit("Unexpected voice list")
        for name in sorted(names):
            files[folder / name] = voices / name.replace("SC101_", "SCR_")
    pending = {}
    for dest, src in files.items():
        if not src.is_file() or src.stat().st_size < 1000:
            raise SystemExit(f"Missing or empty file: {src}")
        if not dest.exists():
            pending[dest] = src
        elif dest.read_bytes() != src.read_bytes():
            raise SystemExit(f"Back up and rename this existing file first: {dest}")
    for dest, src in pending.items():
        with src.open("rb") as incoming, dest.open("xb") as outgoing:
            shutil.copyfileobj(incoming, outgoing)
        if dest.read_bytes() != src.read_bytes():
            raise OSError(f"Copy verification failed: {dest}")
    print(f"Verified {len(files)} files in {folder}")
    if not select:
        return
    original = config.read_bytes()
    updated, count = re.subn(rb"(?m)^item_filter=[^\r\n]*", b"item_filter=" + source.name.encode("ascii"), original)
    if count != 1:
        raise SystemExit("Select the filter manually. Expected one item_filter setting.")
    if original != updated:
        backup = config.with_suffix(".ini.before-starcraft-" + datetime.now().strftime("%Y%m%d-%H%M%S-%f") + ".bak")
        with backup.open("xb") as f:
            f.write(original)
        print(f"Settings backup saved to {backup}")
        with tempfile.NamedTemporaryFile(dir=folder, delete=False) as f:
            f.write(updated)
        stage = Path(f.name)
        try:
            if config.read_bytes() != original or backup.read_bytes() != original:
                raise SystemExit("Settings changed during installation. Selection skipped.")
            stage.replace(config)
        finally:
            stage.unlink(missing_ok=True)
    if config.read_bytes() != updated:
        raise OSError("Settings verification failed")
    print(f"Selected {source.name} for the next launch")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="PoE 2 filter folder in Documents/My Games")
    parser.add_argument("--voices", type=Path, help="Folder containing 24 SCR_*.mp3 clips")
    parser.add_argument("--select", action="store_true", help="Back up settings and select the filter")
    install(**vars(parser.parse_args()))
