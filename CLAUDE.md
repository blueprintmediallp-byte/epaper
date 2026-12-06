# AI Video Editing Workspace

This repo is my workspace for planning, editing, and exporting videos with Claude's help. Always work inside this structure and keep files where they belong.

## Folder map

| Folder | What lives there |
|---|---|
| `raw-videos/` | Original footage. **Read-only: never modify, move, or delete.** |
| `references/` | Scripts, briefs, shot lists, transcripts, per-project research |
| `inspirations/` | Links, screenshots, and clips showing the style I like |
| `brand-kit/` | Logos, colors, typography, bumpers, tone-of-voice (`brand-guide.md`) |
| `assets/music/` | Background music |
| `assets/sfx/` | Sound effects |
| `assets/images/` | Overlays, stills, graphics |
| `assets/fonts/` | Font files for titles and captions |
| `skills/` | Reusable workflow instructions (e.g. caption style, export checklist) |
| `projects/` | One sub-folder per video (brief, script, edit notes, working files) |
| `exports/` | Final rendered videos, thumbnails, captions |

Each folder has a `README.md` with details.

## How I work

1. Start a new video by creating `projects/<yyyy-mm-dd>_<name>/` with a `brief.md`.
2. Read `brand-kit/`, `inspirations/`, and relevant `skills/` before proposing an edit.
3. Reference source clips from `raw-videos/` by path; don't copy them.
4. Write the cut list and decisions to `edit-notes.md` in the project folder.
5. Save finished renders to `exports/` using `<project>_<platform>_v<N>.mp4`.

## My editing style  (fill this in)

Claude: don't assume these. If a field below is blank, ask me before making creative decisions and then record my answer here.

- **Pacing / cut style:**
- **Typical length and platforms:** (e.g. YouTube, Reels, TikTok, Shorts)
- **Aspect ratios:**
- **Captions:** (font, size, position, highlight style)
- **Music and sound:** (genre, loudness, ducking under voice)
- **Color / look:**
- **Transitions and effects:** (what I like, what to avoid)
- **Intros / outros:**
- **Things I never want:**

## Tools

| Tool | Use | How |
|---|---|---|
| FFmpeg / ffprobe | cutting, converting, audio, burning subtitles | `ffmpeg`, `ffprobe` |
| yt-dlp | download source video/audio | `yt-dlp <url>` (needs `~/.local/bin` on PATH) |
| Whisper | transcripts and captions (SRT/VTT/JSON) | `whisper file.mp4 --model small --output_format srt` |
| Remotion | React-based motion graphics and captions | `projects/remotion-starter` (`npm run dev`, `npx remotion render`) |
| Hyperframes | HTML-to-video compositions | `projects/hyperframes-starter` (`hyperframes preview`, `hyperframes render`) |
| Openverse | free music and SFX search/download | `python3 skills/openverse-audio/openverse_audio.py --help` |

- In the cloud container, Remotion uses the pre-installed Chromium (set in `remotion.config.ts`); outbound network is limited, so downloads from non-allowed hosts fail with a proxy 403.
- Whisper downloads its model on first run (`openaipublic.azureedge.net`). Use `--model_dir` to point at a local copy if that host is blocked.
- ElevenLabs tools are connected for voiceover, transcription and image/video generation. They spend credits, so confirm before long or repeated generations.

## Rules

- Never overwrite files in `raw-videos/`; write outputs to `projects/` or `exports/`.
- Use descriptive, sortable file names (lowercase, hyphens, date prefix for projects).
- Large media files are not meant for git. Add `.gitignore` rules for `raw-videos/` and `exports/` media when asked.
- Note licenses/sources for music, SFX, and stock images.
