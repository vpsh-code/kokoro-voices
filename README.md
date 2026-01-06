# Kokoro to VoxCPM Voice Exporter

This tool generates the required voice directory structure for [VoxCPM](https://github.com/voxcpm). It extracts 28 American and British voices from the Kokoro-82M model.

## Setup
1. Install [uv](https://docs.astral.sh/uv/)
2. Run the exporter:
   ```bash
   uv run main.py
   ```

## Output Location
Voices are saved to `~/.cache/ane_tts/voices/`
