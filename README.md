# Music Transcription

A Codex skill for turning recordings into editable scores and correcting them by ear. It guides an agent through short listening comparisons, from the first pickup to the last release.

Listen to the [sample transcription in Vocal Scorebook](https://vocal-scorebook.zackary11.chatgpt.site/?score=nagisa-no-shooting-star) and compare it with the [original song on YouTube](https://www.youtube.com/watch?v=IqC7p9BsJJE).

A singer can hold a vowel across a pitch change while the next word waits for the downbeat. If the score moves the word too soon, the line can start and end on time and still sound wrong. This skill helps locate that kind of error by comparing the recording, the written line and the sound the player produces.

## What you can ask for

- Transcribe a recording into separate instrumental and vocal parts, a lead sheet, MIDI or a playable reduction.
- Review each song in [multiple independent listening rounds](skills/music-transcription/SKILL.md#run-independent-listening-rounds), comparing short, overlapping passages through the final decay.
- Align sung syllables, written lyrics, pronunciation and Japanese furigana.
- Refine playback while keeping performance choices in the editable score.

The [skill](skills/music-transcription/SKILL.md) and [diagnostic guide](skills/music-transcription/references/diagnostics.md) are plain Markdown. The agent needs access to the source audio and a way to listen. Available score editors, renderers and voice libraries determine which formats and sounds it can produce. This repository includes no recordings, models or instrument libraries.

## Install in Codex

From the root of a local checkout, copy the complete [music-transcription](skills/music-transcription) directory into your Codex skills directory. On macOS or Linux, the following command leaves an existing installation alone.

```sh
dest="${CODEX_HOME:-$HOME/.codex}/skills"
mkdir -p "$dest"
if [ -e "$dest/music-transcription" ] || [ -L "$dest/music-transcription" ]; then
  echo "An installation already exists. Review local changes before replacing it."
else
  cp -R skills/music-transcription "$dest/"
fi
```

Start a new Codex session and mention `$music-transcription`. Attach your own recording and, for revisions, the existing score or render. Specify the target player, output format and any passage you want checked first.

> Use $music-transcription to transcribe this recording into an editable multitrack score. Keep each singer on a separate track. Check the vocal entrances and harmonies solo, then listen with the band.

> Use $music-transcription to review the second chorus. The words sound early after a held note. Compare each repeat with the recording and the previous take. Keep the accompaniment unchanged.

## Compare takes locally

The optional [comparison script](skills/music-transcription/scripts/compare.py) uses Python 3 and FFmpeg on your PATH. It assembles short listening excerpts from existing audio files. It uses the Python standard library and runs independently of Codex.

```sh
python3 skills/music-transcription/scripts/compare.py source.wav revised.wav \
  --previous earlier.wav --at 18 57 --duration 4 --out comparison.wav
```

At each selected source time, the WAV plays **source → earlier take → revision**. Omit `--previous` for a two-way comparison. Use a new output filename each time.

| Option | When to use it |
| --- | --- |
| `--at` and `--duration` | Choose start times and the length of each excerpt in seconds. |
| `--offset` | Align the current render. Subtract the source event time from the same event's render time. A render with a half-second count-in needs `--offset 0.5`. |
| `--previous-offset` | Set a different offset for the earlier take. It defaults to `--offset`. |
| `--raw` | Preserve relative levels when judging mix changes. The default matches average levels across the selection using one gain per recording. |
| `--levels` | Inspect level readings and preview gains when troubleshooting. |

If the tempo changes between takes, align each passage separately. Listen across the next entrance to check the join.

## Run the tests

With Python 3 and FFmpeg available, run the following from the repository root.

```sh
python3 -m unittest discover -s tests -v
```

The tests generate temporary audio and check clip order, alignment, level handling and output protection. Musical accuracy still requires listening to the performance.

## License

[MIT](LICENSE)
