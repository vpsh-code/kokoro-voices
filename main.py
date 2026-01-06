import os
import json
import soundfile as sf
from pathlib import Path
from kokoro import KPipeline

def setup_ane_tts_voices():
    # Target directory as requested
    base_path = Path.home() / ".cache" / "ane_tts" / "voices"
    base_path.mkdir(parents=True, exist_ok=True)
    
    prompt_text = "The quick brown fox jumps over the lazy dog."
    
    # Standard Kokoro v1.0 English Voice List
    voice_map = {
        'a': [
            'af_alloy', 'af_aoide', 'af_bella', 'af_heart', 'af_jessica', 
            'af_kore', 'af_nicole', 'af_nova', 'af_river', 'af_sarah', 
            'af_sky', 'am_adam', 'am_echo', 'am_eric', 'am_fenrir', 
            'am_liam', 'am_michael', 'am_onyx', 'am_puck', 'am_santa'
        ],
        'b': [
            'bf_alice', 'bf_emma', 'bf_isabella', 'bf_lily', 
            'bm_daniel', 'bm_fable', 'bm_george', 'bm_lewis'
        ]
    }

    print(f"🚀 Initializing ANE TTS Voice Export")
    print(f"Target: {base_path}\n")

    for lang_code, voices in voice_map.items():
        print(f"--- Processing {lang_code.upper()} Voices ---")
        # Explicitly setting repo_id to avoid warnings in logs
        pipeline = KPipeline(lang_code=lang_code, repo_id='hexgrad/Kokoro-82M')
        
        for voice_id in voices:
            voice_dir = base_path / voice_id
            voice_dir.mkdir(parents=True, exist_ok=True)
            
            wav_path = voice_dir / "prompt.wav"
            json_path = voice_dir / "metadata.json"

            # Skip if already exists to save time/resources
            if wav_path.exists() and json_path.exists():
                print(f"  [-] {voice_id} (Already exists, skipping)")
                continue

            try:
                # Generate Audio
                generator = pipeline(prompt_text, voice=voice_id, speed=1.0)
                for _, _, audio in generator:
                    sf.write(str(wav_path), audio, 24000)
                    break 
                
                # Create metadata.json
                metadata = {
                    "name": voice_id,
                    "prompt_text": prompt_text,
                    "language": "American" if lang_code == 'a' else "British"
                }
                with open(json_path, 'w', encoding='utf-8') as f:
                    json.dump(metadata, f, indent=4)
                
                print(f"  [✓] {voice_id} (Generated)")
            except Exception as e:
                print(f"  [X] {voice_id} failed: {e}")

    print(f"\n✅ Setup complete. Voices available at: {base_path}")

if __name__ == "__main__":
    setup_ane_tts_voices()
