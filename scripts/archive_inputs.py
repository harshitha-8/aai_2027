"""Read reproduction inputs without retaining multiple top-level ZIPs."""
from pathlib import Path
import zipfile


def reviewer_archive_bytes(root: Path, preferred_name: str) -> bytes:
    """Use a standalone build output, or the retained package's embedded copy."""
    preferred = root / "releases" / preferred_name
    if preferred.is_file():
        return preferred.read_bytes()
    retained = root / "releases" / "AgriAI2027_Writing_Review_Overleaf.zip"
    with zipfile.ZipFile(retained) as package:
        return package.read("REVIEWER_REPRODUCTION.zip")
