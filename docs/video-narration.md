# "From Alert Flood to Human Focus" — Voiceover

**Voice direction:** male, American accent, professional and measured — calm authority,
not hype. Think enterprise product film. Slight pause between scenes. ~130 wpm.

The animation ([`src/assets/media/alert-to-focus.html`](../src/assets/media/alert-to-focus.html))
plays narration from `src/assets/media/narration.mp3` and switches scenes off the audio
clock at these cue times, so pace each line to land inside its window.

## Script (timed)

| Scene | Window | Line |
|-------|--------|------|
| 1 — Flood | 0:00–0:09 | "Every day, your security tools raise thousands of alerts. SIEM. EDR. A relentless flood — and most of it is noise." |
| 2 — Engage | 0:09–0:19 | "Kognis sits inside that stream. The instant alerts arrive, it takes over — collapsing duplicates into one, and correlating SIEM and EDR into a single incident." |
| 3 — Investigate | 0:19–0:34 | "Then it investigates. For every alert, Kognis builds the timeline, enriches the hosts, users, and addresses involved, and weighs the evidence. Routine false positives close automatically — each with a written rationale and a confidence score." |
| 4 — Human | 0:34–0:49 | "What remains is what truly needs judgment. A handful of real threats, escalated to your analysts — each with a full investigation already attached. Thousands became five." |
| 5 — Close | 0:49–1:00 | "Kognis. Every alert investigated. Every decision documented. Humans decide only what matters." |

Full script as one block is in [`narration.txt`](narration.txt).

## Generate the voice (natural male US)

No TTS engine exists in this repo's build environment, so generate the audio on a machine
with internet/API access. Any of these give a professional male US voice:

- **OpenAI TTS** — voice `onyx` or `echo`
- **ElevenLabs** — a male US preset (e.g. "Adam")
- **Azure Neural TTS** — `en-US-GuyNeural` or `en-US-DavisNeural`
- **Amazon Polly** — `Matthew` (neural)
- **Google Cloud TTS** — `en-US-Neural2-D`

Example (OpenAI, one file):
```bash
export OPENAI_API_KEY=sk-...
curl -s https://api.openai.com/v1/audio/speech \
  -H "Authorization: Bearer $OPENAI_API_KEY" -H "Content-Type: application/json" \
  -d @- <<'JSON' --output src/assets/media/narration.mp3
{"model":"gpt-4o-mini-tts","voice":"onyx","format":"mp3",
 "instructions":"Male, American accent, professional and measured; calm authority, brief pauses between sentences.",
 "input":"Every day, your security tools raise thousands of alerts. SIEM. EDR. A relentless flood — and most of it is noise. Kognis sits inside that stream. The instant alerts arrive, it takes over — collapsing duplicates into one, and correlating SIEM and EDR into a single incident. Then it investigates. For every alert, Kognis builds the timeline, enriches the hosts, users, and addresses involved, and weighs the evidence. Routine false positives close automatically — each with a written rationale and a confidence score. What remains is what truly needs judgment. A handful of real threats, escalated to your analysts — each with a full investigation already attached. Thousands became five. Kognis. Every alert investigated. Every decision documented. Humans decide only what matters."}
JSON
```

### Perfect scene-sync (optional, recommended)
Generate one clip per scene, pad each to its exact window, and concatenate — then the
voice lands exactly on each transition (needs `ffmpeg`):
```bash
# after making scene1.mp3 … scene5.mp3, pad to 9,10,15,15,11 s:
for n in "1 9" "2 10" "3 15" "4 15" "5 11"; do set -- $n; \
  ffmpeg -y -i scene$1.mp3 -af "apad=pad_dur=$2" -t $2 pad$1.mp3; done
printf "file pad1.mp3\nfile pad2.mp3\nfile pad3.mp3\nfile pad4.mp3\nfile pad5.mp3\n" > list.txt
ffmpeg -y -f concat -safe 0 -i list.txt -c copy src/assets/media/narration.mp3
```

## Get an .mp4 with the audio baked in
Two paths (both need a machine with the tools):

1. **Easiest — screen record:** open `alert-to-focus.html`, click **🔊 Play with sound**,
   and capture the tab with OBS/QuickTime (records video + audio together).
2. **Deterministic — render + mux:** render the silent video, then add the voice:
   ```bash
   npx timecut src/assets/media/alert-to-focus.html \
     --viewport=1280,720 --fps=30 --duration=60 --output=silent.mp4
   ffmpeg -i silent.mp4 -i src/assets/media/narration.mp3 \
     -c:v copy -c:a aac -b:a 192k -shortest alert-to-focus.mp4
   ```

Once `narration.mp3` is in place, the HTML plays it in sync with the on-screen captions —
no other change needed.
