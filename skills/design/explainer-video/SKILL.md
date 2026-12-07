---
name: explainer-video
description: 'Use when asked for a video, narrated walkthrough or explainer of an HTML page or feature: slides in the page''s style, Supertonic voiceover, ffmpeg MP4.'
---

# explainer-video

Turns an explainer HTML page into a narrated MP4 in the same visual style. One slide per scene, a
Supertonic voiceover per scene, ffmpeg assembles the clips and an SRT of the narration. Narration and
slide drafting are done by Haiku subagents; the rendering, voice and assembly are scripts.

## When to use

- Jivesh asks for a video, narrated walkthrough or explainer of a page or a feature.
- The page already exists (use the `html` skill first if it does not).
- The result is for Jivesh to watch or share; it is not a product marketing film.

## Inputs

- An HTML explainer page (self-contained, with its CSS variables), or the sources to build one first
  with the `html` skill.
- A scene list: 8 to 10 scenes, each one point. Target 3 to 5 minutes at 120 to 140 words a minute.
- Real screenshots: extract base64 images from the page to files, and reuse them. Never draw a fake UI.

## Steps

1. **Outline the scenes.** One point per scene, written from the page's own sections. Each scene gets
   a plain heading that states the point ("What the centre sees", not a teaser).
2. **Draft each scene in parallel with Haiku.** One `Agent` call per scene with `model: "haiku"`.
   Each brief gives: the scene's facts copied from the source page, the word budget (about 50 to 80),
   the voice rules (short sentences, address the viewer as "you", no invented numbers, no internal ids),
   and the slide's job. Each agent returns the narration text and the slide body HTML.
   Keep the briefs small; do not paste the whole page into each one.
3. **Write the narration file.** Collect the texts into `narration.json`:
   `{"scenes": [{"id": "01", "title": "...", "text": "..."}]}`.
4. **Write the deck file.** `deck.json` holds the page's CSS (its `<style>` block, minus any page
   wrapper width), an `assets` folder for images (relative to the deck), and one slide per scene:
   `{"css": "...", "assets": ".", "slides": [{"id": "01", "body": "<div>...</div>"}]}`.
   Put screenshots in a folder next to the deck and reference them as `img/<name>.png`.
5. **Render the slides.** `node scripts/slides.mjs deck.json <work>/out --playwright <dir>`.
   `<dir>` is the folder that holds a Playwright install (the directory whose `package.json` names
   the browser library). It writes `out/png/NN.png` at 1920x1080, and `out/html/NN.html` to inspect.
6. **Render the voice.** `python3 scripts/voice.py narration.json <work>/wavs --speed 0.7`.
   It re-runs itself with the Supertonic venv (default `~/.agents/tts/venv`; pass `--venv` to change).
   The voice is the first line of `~/.agents/tts/voice`, or pass `--voice`. Speed must stay between
   0.7 and 2.0; 0.7 gives about 120 to 140 words a minute. It writes `NN.wav` and `durations.json`.
   It does not play audio and does not use the speak socket. Voice runs on the Mac only; Supertonic is
   not installed on the devbox.
7. **Assemble.** `bash scripts/assemble.sh narration.json <work>/out/png <work>/wavs <dest-base>`.
   Each scene is a still that lasts its WAV length plus 0.4 s, with plain cuts. It writes
   `<dest-base>.mp4` (H.264, AAC, 1920x1080) and `<dest-base>.srt`, the SRT of the narration. Captions
   are not burned in.
8. **Check the result, and look at it.**
   - `ffprobe -v error -show_entries format=duration -of csv=p=0 <mp4>` against the sum of
     `durations.json` plus 0.4 s per scene. Video and audio stream durations must match within 0.1 s.
   - `ffprobe -show_streams` shows H.264 and AAC, 1920x1080.
   - One frame per scene: `ffmpeg -ss <mid-scene> -i <mp4> -frames:v 1 frame.png`, then look at each
     frame. Check that the slide is the right scene, its images load, and nothing is cut off.
9. **Open it.** A page or video is not done until it is opened for Jivesh on the Mac (`open <path>`).

## Scripts

- `scripts/slides.mjs <deck.json> <out-dir> [--playwright <dir>]`: HTML slides to PNG, 1920x1080.
- `scripts/voice.py <narration.json> <out-dir> [--venv <dir>] [--voice <name>] [--speed 0.7] [--steps 5]`:
  narration to WAV per scene, with Supertonic.
- `scripts/assemble.sh <narration.json> <png-dir> <wav-dir> <out-base>`: PNGs plus WAVs to MP4 and SRT.

## Rules

- Every fact comes from the source page or a source the user named. Do not invent numbers, names,
  dates or status. If a fact is missing or still open, say it is open on the slide and in the report.
- Newer facts from the user win over the page. If the page and the user disagree, say so in the report.
- Narration speaks to the viewer as "you", calmly, about 120 to 140 words a minute.
- Titles state the point. No puns, teasers or cute names.
- Do not put client names, secrets, tokens or private paths into a skill or a public repo. Check the
  deck and narration for them before publishing anything made with this skill.
- Work files go in a fresh folder under `/tmp`. Delete only with `/usr/bin/trash`, after looking.
