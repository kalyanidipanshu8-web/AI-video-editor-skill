# Installation Guide (`ai-reel-editor`)

## 1. Install the Skill Into Google Antigravity

Extract `ai-reel-editor-skill.zip` so `SKILL.md` sits inside your Antigravity skills folder:

- **Global install (recommended — works across every project):**
  - Windows: `C:\Users\<YOUR_USER>\.gemini\config\skills\ai-reel-editor\SKILL.md`
  - macOS / Linux: `~/.gemini/config/skills/ai-reel-editor/SKILL.md`
- **Or workspace-only install:**
  - `<your-project>/.agents/skills/ai-reel-editor/SKILL.md`

## 2. System Requirements

- **Python 3.10+** (with `numpy`, `playwright`, and `yt-dlp`)
- **FFmpeg & ffprobe** on `PATH`
- **Google Chrome** (or Playwright Chromium) for HTML5 Canvas / WebGL overlay frame capture
- **Git** (needed if you want the agent to clone missing companion GitHub repositories)

## 3. Audit & Install Companion GitHub Repositories

Run the non-destructive audit from inside the skill folder (or your workspace):

```bash
python scripts/setup_check.py --workspace .
```

To install only the **missing** companion skills (`threejs-*`, `watch`, `rea-video`, `shot-director`, `webapp-testing`) from GitHub into `~/.gemini/config/skills/` without overwriting anything you already have:

```bash
python scripts/install_repos.py --target global --install-missing
```

Add `--install-python-deps` if you also want the installer to install missing Python packages (`numpy`, `playwright`, `yt-dlp`) into your active Python environment.

### Manual GitHub Links

- Three.js Skills: https://github.com/CloudAI-X/threejs-skills
- Watch: https://github.com/bradautomates/claude-video
- REA Video: https://github.com/JuneYaooo/rea-video
- Shot Director: https://github.com/AustinZ21/cinematic-skills *(install `shot-director` subfolder only)*
- Webapp Testing: https://github.com/anthropics/skills *(install `webapp-testing` subfolder only)*
