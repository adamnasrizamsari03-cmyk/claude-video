---
name: vox-paper-video
description: Adam's house format for presentation videos - a paper-collage explainer (Vox-like look, original design) in Arabic, 1920x1080, with his own recorded voice, Arabic captions and soft music. Use for any "buat video", "video presentation", "video macam sebelum ni", or a new script he wants turned into a video.
---

# Vox-paper presentation video (Adam's standing format)

Made first for a da'wah presentation (`video/`). Start every new video from
`templates/vox-paper/` and keep this format unless Adam asks otherwise.
Talk to Adam in Malay; on-screen text and captions follow the script's language (Arabic so far).

## HARD RULE: never exceed the time Adam gives

The finished video must be **at or under** the length he names (e.g. "2 minit" = ≤ 2:00.0).
Never deliver a render that runs over, and never "round" it. If he names no length, ask once.

- **Budget the script, not the edit.** Adam reads Arabic at about **1.1 words/s**
  (measured: 226 words in 198 s, Dec 2026). Word budget =
  `(limit_s − 3 − 0.8 × sections) × 1.05`, so 2:00 with 6 sections ≈ **118 words**.
  Count the words of the edited script (headings included) and cut until it fits before
  showing the plan; state "± N patah perkataan ≈ M:SS" in the plan. Re-measure his rate
  from each new set of recordings and update the number above.
- **Recording guide** gives each section its own target seconds (proportional to its words)
  and the total, and asks him to keep within it.
- **After his voice arrives**, compute: total = Σ voice + 0.4 lead + 0.6 per scene change + 2 s tail.
  If it is over the limit, in this order: (1) cut pauses longer than 0.35 s inside each clip
  (`silenceremove` / trim by transcript gaps); (2) shrink scene gaps to 0.3 s and the tail to 1 s;
  (3) speed the voice with `atempo` up to **1.10×** (never more); (4) if still over, do not render
  as is: cut the least important sentences out of his recording with `tools/shorten-voice.py`
  (snaps cuts to silence, shortens pauses; keep every step heading and every ayah/hadith; drop
  attributions, stories, examples and recap lines first; also drop any line he read twice).
  He chose this over re-recording for the first video (Dec 2026). Then remove or retime the
  scene beats for the cut lines and rebuild captions from a fresh transcript. Keep the full
  recordings in `assets/voice-full/`.
- Before delivering, read the rendered duration with ffprobe and confirm it is ≤ the limit;
  report it as "M:SS / had M:SS".

## Workflow (do these in order)

1. **Edit the script** he pastes: tighten it for spoken delivery, keep every point,
   fact-check Qur'an/hadith (exact wording of ayat, correct takhrij, sirah details) and
   list every correction for him. Section headings ("الخطوة الأولى: …") are read aloud.
2. **Show the plan first** (edited script, scene table with timings, visual style) and wait
   for "proceed". Ask only what is open; his defaults are below.
3. **Build** a copy: `cp -r templates/vox-paper <new-folder>`; load `/hyperframes` and follow
   its contract. Reuse the scene patterns below; rewrite copy and beats for the new script.
   Render a preview without voice so he can see it, plus a recording guide
   (`SKRIP-RAKAMAN.md`: one table row per section, tips: quiet room, phone ~20 cm,
   one file per section, pause 1 s between sentences).
4. **Voice**: he sends **one .m4a per section**. Identify each by transcript, not by filename.
   `tools/process-voice.sh in.m4a assets/voice/0N-name.mp3` (high-pass, denoise, -16 LUFS).
5. **Transcribe** with `tools/transcribe.py` (Whisper small, word timestamps). Caption text
   comes from the edited script adjusted to what he actually said (e.g. he said his full
   name "آدم نصري بن زمسري" instead of "العضو الثالث"); timing from the transcript
   (cue start = first word − 0.15 s). Write `captions.json`, run `node tools/build-captions.mjs`.
   Merge cues shorter than ~1.5 s into a neighbour.
6. **Timeline**: scene N starts 0.6 s after voice N−1 ends; voice N starts 0.4 s after its
   scene starts; root ends ~3 s after the last voice. Retime every beat inside each scene
   to the word that names it (t = word time + 0.4). No still stretch over 3 s.
7. **Check → snapshot → render** (`npx hyperframes check`, `snapshot --at …`, `render -o renders/<name>.mp4`).
   Verify duration, 1920x1080, loudness (~-14 LUFS), audio present. Commit, push, send the MP4.
8. Report the final length against his limit (must be ≤ it; see the hard rule above).

## Look

| Item | Value |
|---|---|
| Canvas | 1920×1080, 30 fps (YouTube landscape) |
| Paper | `#f1e9d8` + feTurbulence fibre texture + vignette; grain overlay 18% multiply |
| Ink / accent | ink `#1f1b16`, highlighter `#ffd43b`, green `#1f5f4a`, red marker `#c8553d`, night `#20314a` |
| Fonts (`assets/fonts`, from @fontsource) | Reem Kufi 700 = headlines; Amiri 700 = Qur'an/hadith; Cairo 700/800 = body, labels, captions |
| Direction | `direction: rtl` on every scene root; Arabic-Indic digits ١٢٣٤ |
| Captions | bottom 64 px, Cairo 800 44 px, cream text on `rgba(31,27,22,.86)` pill, 0.18 s rise-in |
| Cards | cream `#fffaf0`, 4 px ink border, hard offset shadow `12px 14px 0 rgba(0,0,0,.18)`, slight rotation |

## Scene patterns (in `templates/vox-paper/compositions/`)

- **Chapter card**: big filled green numeral + Reem Kufi title with highlighter sweep (`.mk` + `.hl`, `isolation: isolate`).
- **Quote card**: hadith in Amiri inside a card, green "قال النبي ﷺ" tab, source line (متفق عليه …); highlight the key word when spoken.
- **Ayah frame**: double green rules, Amiri green, surah:ayah below.
- **Route**: dotted path drawing through numbered stops (agenda / steps).
- **Stickers crossed out**: wrong motives on stickers, red marker strike drawn on, then a green stamp for the right answer.
- **Checklist notebook** beside a night-sky panel; ticks draw on per question.
- **Habit grid**: rows of dots filling day by day (consistency).
- **Night sky**: crescent, stars, Amiri gold title (qiyam, surah).
- **Schematic map**: parchment card, pins, red route draw-on, labelled "مخطط توضيحي".
- **Network**: centre node with lines drawing out to labelled nodes.
- **Converge**: four summary tiles fly into a heart that fills ("قلب سليم").
- **Poster**: full green ground, one Amiri line with one gold word.
- **End card**: "شكرًا لكم", hand-over line with arrow, salam.

## Sound

- Voice clips on track 9 at volume 1. Music `assets/bgm/bgm.mp3` (MusicGen: calm oud/strings/soft frame drum,
  72 bpm, `tools/gen_music.py`, crossfade-looped to length, -18 LUFS) at **0.2** under voice.
- Effects only: soft whoosh on scene cuts (alternate `whoosh` / `whoosh-short`, 0.3), pop on stamp/heart (0.4),
  placed so the transient lands one frame after the picture.

## Environment notes

- Music/transcription need `huggingface.co`, `us.aws.cdn.hf.co`, `cas-server.xethub.hf.co` allowed and
  `HF_HUB_DISABLE_XET=1`; PyTorch installs from PyPI (download.pytorch.org is blocked).
- The ElevenLabs key saved on the environment returned 401 (invalid) on 2026-12-20; don't rely on it until he replaces it.
- Fonts: GitHub raw is blocked; use `npm pack @fontsource/<font>` and copy the `arabic-*-normal.woff2` files.
