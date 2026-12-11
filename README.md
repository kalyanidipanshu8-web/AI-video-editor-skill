# AI Reel Editor — Community Edition

Turn any raw talking-head video into a polished, high-retention Instagram Reel / YouTube Short (`1080×1920`, `30 FPS`, H.264/AAC) using reference-driven AI editing inside **Google Antigravity**.

## What Is Included

- **Built-in Reference Style A:** Dark moody studio talking-head punch-ins, mixed-weight editorial captions with `#DC2626` red highlight pills, alternating full-screen textured off-white studio 3D intercut cards, `-16 LUFS` voice mastering, BPM bed & UI SFX.
- **Built-in Reference Style B:** White topographic contour card frame, rounded floating studio viewport, persistent top black CTA pill (`COMMENT "..."`), rapid gold/white hook typography, and impact transitions.
- **Custom Style Cloning:** Give Antigravity any reference `.mp4` or video link — the agent watches it, reverse-engineers every cut, font, transition, card, and sound cue, recreates the overlay engine, and edits your video to match.
- **Automated Companion Repo Installer:** Includes an audit tool and consent-gated installer for all 5 companion GitHub skill repositories.

## Companion GitHub Repositories Used

| Skill | Repository URL | Purpose |
|---|---|---|
| **Three.js Skills (`threejs-*`)** | https://github.com/CloudAI-X/threejs-skills | 3D motion cards, extruded typography, lighting, animation |
| **Watch (`watch`)** | https://github.com/bradautomates/claude-video | Downloads/reads reference videos, extracts frames & transcripts |
| **REA Video (`rea-video`)** | https://github.com/JuneYaooo/rea-video | Reverse-engineers edits, overlays, pacing, and SFX |
| **Shot Director (`shot-director`)** | https://github.com/AustinZ21/cinematic-skills | Camera framing, focal rhythm, and cut transitions |
| **Webapp Testing (`webapp-testing`)** | https://github.com/anthropics/skills | Deterministic headless Playwright frame rendering & checks |

## Quick Start

See [INSTALL.md](./INSTALL.md) for unzip instructions, then say inside Google Antigravity:

> "Use `ai-reel-editor` to edit my video."

The agent will automatically audit your setup, offer to install any missing GitHub repositories (with your permission), ask which video style you want (**Style A**, **Style B**, or **Custom Reference**), analyze any references you provide, and render your verified MP4 + `.srt`.
