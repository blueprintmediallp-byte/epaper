# openverse-audio

Search and download free-licensed **music** and **sound effects** from [Openverse](https://openverse.org),
which includes Freesound (SFX), Jamendo and Wikimedia Commons audio. No API key needed for light use.

```bash
# search (kind: sfx | music; --source e.g. freesound, jamendo, wikimedia_audio)
python3 skills/openverse-audio/openverse_audio.py search "door slam" --kind sfx --source freesound --limit 5
python3 skills/openverse-audio/openverse_audio.py search "calm piano" --kind music

# download by id into assets/sfx or assets/music (license + credit logged in licenses.md)
python3 skills/openverse-audio/openverse_audio.py download <id> --kind sfx
```

Defaults to commercial-use licenses. Many are CC BY, so credit the creator; `licenses.md` has what you need.

**Network note:** the cloud environment must allow `api.openverse.org` plus the host serving each file
(e.g. `cdn.freesound.org`, `upload.wikimedia.org`). Without that, calls fail with a proxy 403.
