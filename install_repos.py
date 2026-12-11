#!/usr/bin/env python3
"""Consent-gated, non-destructive companion GitHub repository installer."""

import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REPOS = [
    {
        "id": "threejs-skills",
        "url": "https://github.com/CloudAI-X/threejs-skills.git",
        "display": "Three.js Skills (threejs-*)",
        "mode": "glob",
        "pattern": "threejs-*",
    },
    {
        "id": "watch",
        "url": "https://github.com/bradautomates/claude-video.git",
        "display": "Watch (watch)",
        "mode": "named",
        "skill_names": ["watch"],
    },
    {
        "id": "rea-video",
        "url": "https://github.com/JuneYaooo/rea-video.git",
        "display": "REA Video (rea-video)",
        "mode": "named",
        "skill_names": ["rea-video"],
    },
    {
        "id": "shot-director",
        "url": "https://github.com/AustinZ21/cinematic-skills.git",
        "display": "Shot Director (shot-director only)",
        "mode": "named",
        "skill_names": ["shot-director"],
    },
    {
        "id": "webapp-testing",
        "url": "https://github.com/anthropics/skills.git",
        "display": "Webapp Testing (webapp-testing only)",
        "mode": "named",
        "skill_names": ["webapp-testing"],
    },
]


def _resolve_target_dir(target: str, workspace: Path) -> Path:
    if target == "workspace":
        return workspace / ".agents" / "skills"
    return Path.home() / ".gemini" / "config" / "skills"


def _find_skill_dirs(repo_root: Path, spec: dict) -> dict[str, Path]:
    found: dict[str, Path] = {}
    if spec["mode"] == "glob":
        for skill_md in repo_root.rglob("SKILL.md"):
            folder = skill_md.parent
            if folder.name.startswith("threejs-"):
                found[folder.name] = folder
    else:
        wanted = set(spec["skill_names"])
        for skill_md in repo_root.rglob("SKILL.md"):
            folder = skill_md.parent
            if folder.name in wanted:
                found[folder.name] = folder
        # Fallback if repo root itself is the single skill
        if not found and (repo_root / "SKILL.md").exists() and len(wanted) == 1:
            name = next(iter(wanted))
            found[name] = repo_root
    return found


def main() -> None:
    parser = argparse.ArgumentParser(description="Safely install missing Antigravity companion skills.")
    parser.add_argument("--target", choices=["global", "workspace"], default="global")
    parser.add_argument("--workspace", default=".")
    parser.add_argument("--install-missing", action="store_true", help="Clone and copy missing skills")
    parser.add_argument("--install-python-deps", action="store_true", help="Install missing Python deps via pip")
    parser.add_argument("--yes", action="store_true", help="Skip interactive prompt (after user consent)")
    args = parser.parse_args()

    dest_root = _resolve_target_dir(args.target, Path(args.workspace).resolve())
    dest_root.mkdir(parents=True, exist_ok=True)

    print(f"Target Antigravity skills directory: {dest_root}")
    print("\nCompanion GitHub Repositories:")
    for r in REPOS:
        print(f"  - {r['display']}: {r['url'][:-4]}")

    if not args.install_missing and not args.install_python_deps:
        print("\nDry listing only. Re-run with --install-missing after user confirmation.")
        return

    if not args.yes:
        ans = input("\nProceed to clone missing repositories into a temp folder and copy only missing skills? [y/N]: ").strip().lower()
        if ans not in {"y", "yes"}:
            print("Aborted by user.")
            return

    if shutil.which("git") is None:
        raise RuntimeError("`git` is required on PATH to clone companion GitHub repositories.")

    if args.install_missing:
        with tempfile.TemporaryDirectory(prefix="agy_skills_") as tmp:
            tmp_path = Path(tmp)
            for spec in REPOS:
                repo_dir = tmp_path / spec["id"]
                print(f"\nCloning {spec['url']} ...")
                subprocess.run(["git", "clone", "--depth", "1", spec["url"], str(repo_dir)], check=True)
                candidates = _find_skill_dirs(repo_dir, spec)
                if not candidates:
                    print(f"  [WARN] No matching SKILL.md found in {spec['id']}")
                    continue
                for skill_name, src_folder in sorted(candidates.items()):
                    dst_folder = dest_root / skill_name
                    if dst_folder.exists():
                        print(f"  [SKIP] {skill_name} already exists (non-destructive policy).")
                    else:
                        shutil.copytree(src_folder, dst_folder, ignore=shutil.ignore_patterns(".git"))
                        print(f"  [INSTALLED] {skill_name} -> {dst_folder}")

    if args.install_python_deps:
        pkgs = ["numpy", "playwright", "yt-dlp"]
        print(f"\nInstalling Python packages into {sys.executable}: {pkgs}")
        subprocess.run([sys.executable, "-m", "pip", "install", *pkgs], check=True)
        subprocess.run([sys.executable, "-m", "playwright", "install", "chromium"], check=True)

    print("\nDone. Run `python scripts/setup_check.py` to verify all companion skills.")


if __name__ == "__main__":
    main()
