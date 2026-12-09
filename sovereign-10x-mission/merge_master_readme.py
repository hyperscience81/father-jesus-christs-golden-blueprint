from pathlib import Path
import hashlib
import json

def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

def main() -> None:
    dl = Path("/storage/emulated/0/Download")
    v1_dir = dl / "TOROIDAL_PIPELINE_6D"
    v2_dir = dl / "TOROIDAL_PIPELINE_6D_V2"

    v1_readme = v1_dir / "README.md"
    v2_readme = v2_dir / "README.md"

    sections = []
    sections.append("# TOROIDAL_PIPELINE_6D - Unified V1 + V2 Master Documentation\n")

    if v1_readme.exists():
        sections.append("## V1 Release Documentation\n")
        sections.append(v1_readme.read_text(encoding="utf-8").strip())
    else:
        sections.append("## V1 Release Documentation\n[Not found at: " + str(v1_readme) + "]")

    sections.append("\n---\n")

    if v2_readme.exists():
        sections.append("## V2 Release Documentation\n")
        sections.append(v2_readme.read_text(encoding="utf-8").strip())
    else:
        sections.append("## V2 Release Documentation\n[Not found at: " + str(v2_readme) + "]")

    sections.append("\n---\n")
    sections.append("## Live Local Stage & Bundle SHA-256 Audit\n")
    sections.append("| Relative Path | Size (Bytes) | Verified SHA-256 Digest |")
    sections.append("|---|---:|---|")

    target_dirs = [d for d in (v1_dir, v2_dir) if d.exists()]
    file_count = 0
    for base in target_dirs:
        for p in sorted(base.rglob("*")):
            if p.is_file():
                rel = p.relative_to(dl)
                digest = sha256_file(p)
                size = p.stat().st_size
                sections.append(f"| `{rel}` | {size} | `{digest}` |")
                file_count += 1

    for bundle_name in (
        "TOROIDAL_PIPELINE_6D_V1_V2_SUPER_BUNDLE.zip",
        "TOROIDAL_PIPELINE_6D_COMPLETE_BUNDLE.zip",
        "TOROIDAL_PIPELINE_6D_V2_BUNDLE.zip",
    ):
        bp = dl / bundle_name
        if bp.exists():
            sections.append(f"| `{bp.name}` | {bp.stat().st_size} | `{sha256_file(bp)}` |")

    out_path = dl / "MASTER_README.md"
    out_text = "\n".join(sections) + "\n"
    out_path.write_text(out_text, encoding="utf-8")

    print(json.dumps({
        "status": "OK",
        "output_file": str(out_path),
        "v1_found": v1_readme.exists(),
        "v2_found": v2_readme.exists(),
        "audited_files": file_count,
        "master_readme_sha256": sha256_file(out_path),
    }, indent=2))

if __name__ == "__main__":
    main()
