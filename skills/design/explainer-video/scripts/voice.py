#!/usr/bin/env python3
"""Narration JSON -> one WAV per scene, through Supertonic (the library in the TTS venv).

Usage: python3 voice.py <narration.json> <out-dir> [--venv ~/.agents/tts/venv] [--voice F4] [--speed 0.65]

narration.json: {"scenes": [{"id": "01", "text": "..."}]}
Writes <out-dir>/NN.wav and <out-dir>/durations.json. Does not play audio (the speak socket is not used).
Speed 0.65 gives about 130 words a minute with the F4 voice; 1.05 (the library default) runs about 215.
"""
import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

DEFAULT_VENV = Path.home() / ".agents" / "tts" / "venv"
DEFAULT_MODEL_DIR = Path.home() / ".agents" / "tts" / "models" / "supertonic-3"


def reexec_in_venv(venv: Path) -> None:
    """Run this script with the venv's interpreter if supertonic is not importable here."""
    py = venv / "bin" / "python"
    if not py.exists():
        sys.exit(f"Supertonic venv not found at {venv}. Pass --venv <path>.")
    if Path(sys.executable).resolve() != py.resolve():
        os.execv(str(py), [str(py), str(Path(__file__).resolve())] + sys.argv[1:])


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("narration")
    ap.add_argument("out_dir")
    ap.add_argument("--venv", default=str(DEFAULT_VENV))
    ap.add_argument("--model-dir", default=str(DEFAULT_MODEL_DIR))
    ap.add_argument("--voice", default=None, help="voice name; default is the first line of ~/.agents/tts/voice")
    ap.add_argument("--speed", type=float, default=0.65)
    ap.add_argument("--steps", type=int, default=5)
    args = ap.parse_args()

    reexec_in_venv(Path(args.venv).expanduser())

    import numpy as np  # noqa: E402  (available only inside the venv)
    from supertonic import TTS  # noqa: E402

    voice = args.voice
    if voice is None:
        voice = (Path.home() / ".agents" / "tts" / "voice").read_text().strip().splitlines()[0]

    spec = json.loads(Path(args.narration).read_text(encoding="utf8"))
    out = Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=True)

    tts = TTS(model="supertonic-3", model_dir=args.model_dir, auto_download=False)
    style = tts.get_voice_style(voice_name=voice)
    durations = {}
    for scene in spec["scenes"]:
        wav, _ = tts.synthesize(
            scene["text"], voice_style=style, lang="en", total_steps=args.steps, speed=args.speed
        )
        path = out / f"{scene['id']}.wav"
        tts.save_audio(np.asarray(wav).reshape(1, -1), str(path))
        dur = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
            capture_output=True, text=True, check=True,
        ).stdout.strip()
        durations[scene["id"]] = float(dur)
        print(f"{scene['id']}.wav {dur}s ({len(scene['text'].split())} words)")
    (out / "durations.json").write_text(json.dumps(durations, indent=2))


if __name__ == "__main__":
    main()
