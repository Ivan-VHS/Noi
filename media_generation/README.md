# Noi: media generation and look-development quality

This lane supports visual references, motion previews, video inspection and sound metadata without changing Noi's offline-first character.

## Prompt and validation workflow

```bash
python media_generation/prompt_builder.py --modality image --brief "Visual look-development reference for a dusk exterior"
python media_generation/prompt_builder.py --modality gif --brief "Short motion study with stable exposure"
python media_generation/prompt_builder.py --modality video --brief "Describe the desired edit and shot continuity"
python media_generation/prompt_builder.py --modality audio --brief "Describe an optional ambient review cue"
python media_generation/quality_gate.py
python -m unittest discover -s tests -p 'test_media_generation*.py' -v
```

## Review rules

Preserve original footage, timecode and color metadata. Treat generated frames as concepts, not calibrated camera/lens data or measured LUTs. Use FFmpeg/ffprobe to inspect codec, resolution, frame rate and audio streams. Review color shifts, banding, flicker, clipping and sync. Do not silently upload local media; external generation must be an explicit user action.

The manifest and quality gate provide provenance, path safety, SHA-256 and available technical checks. Human look-development review remains essential.
