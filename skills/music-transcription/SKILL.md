---
name: music-transcription
description: Transcribe recorded music by ear into editable scores, MIDI, chord charts or multitrack projects. Use for instrumental reductions, identifying parts, checking a score against a recording, aligning sung lyrics and harmonies, and correcting synthesized playback. Excludes speech transcription and lyrics lookup alone.
---

# Music transcription

Start with the requested edition, instrument, player and scope. A lead sheet, a playable reduction and a reconstruction of a studio mix preserve different details. For a revision, locate the file the listener actually heard and keep the preferred score and render available. Confirm the recording version, key, arrangement and playback path before diagnosing a discrepancy. For a new format, try a small import and playback early.

**Let listening decide what to write.** Hear the original phrase before inspecting detections. Sing back the melody or tap the rhythm. Identify the exact word, pitch, attack or release that sounds wrong. Use analysis to distinguish plausible causes. Compare alternatives by ear at performance speed.

## Establish the clock

- Find the pickup, strong downbeats, changes of feel and final release. Test the beat unit and meter against accents, bass movement, chord changes and phrase lengths. Check tuning against stable notes in different registers.
- Map source time to score position and player time. Verify corresponding attacks near the start, middle and end, including any count-in, trimmed silence or export delay. A constant offset suggests a different origin. Drift suggests a tempo or sample-rate problem. A sudden step suggests an edit, missing beat or shortened bar. Use local anchors where tempo varies.
- If the band lines up and the words drift, keep the band clock. Find the last matching vowel and the first displaced consonant. A held note divided in the wrong place can put a run of syllables on the wrong pitches even when both ends of the line match.

## Compare short passages

1. Start at the reported passage. Include the lead-in and release. Alternate the recording, the previous take if available, and the current score rendered in the intended player. Hear the same musical event in each, then play across the join.
2. Keep each comparison short enough to remember individual attacks. Resolve the discrepancy or mark it for follow-up before moving on. For a fast exchange, isolate a word or beat, slow it without shifting pitch, then hear the phrase at normal speed. For a whole-song review use consecutive, slightly overlapping passages through the final decay. Revisit each return, including alternate endings, in its own context.
3. Listen to the mix and the relevant parts separately. For a vocal review, solo **each rendered singer**, including quiet doubles and answers, against the source. A convincing lead can conceal a missing syllable or a backing line in the wrong octave. Check the ensemble again after the edit.
4. Match listening levels for tone and timing. For balance, hold monitoring gain fixed across old and new takes, including adjacent sections. Avoid normalizing individual words or windows. Confirm that you can hear the excerpts. A generated file or a meter reading alone cannot establish a listening result. Keep a change only when the listening comparison supports it.

Use [the comparison helper](scripts/compare.py) with Python and FFmpeg to make local alternating WAV excerpts. Run `python3 scripts/compare.py --help` from this skill's directory. Supply the reference and current render, plus `--previous` for a revision. Give source start times with `--at` and a short window with `--duration`. Each offset is the corresponding take's event time minus the reference event time. Set `--offset` for the current render and `--previous-offset` if the earlier take differs. A clip that starts before the take gets a silent lead-in. Run separately where alignment changes. The default matches average signal levels with a single gain per file across the selection. Use `--raw` for balance. Listen to the WAV before consulting optional `--levels` diagnostics.

## Recover playable parts

- Establish the pulse, bass, chord changes and principal melody. Follow independent lines through entrances, rests, exchanges, instrumental breaks and fades. Listen for fills between words and for high notes that continue through a bass change.
- Work by ear first. Stems and automatic transcriptions can suggest places to check. A stem may contain several instruments or a harmonic of another part. Rewrite the actual notes, voicings, rests and articulations into coherent musical lines. Give each identifiable instrument a meaningful editable part. Describe uncertain roles honestly. A renamed detection still needs musical review.
- Distinguish a new attack from a held note, a glide, a delayed echo and a ringing string. Preserve intentional offbeats and rearticulations. Use ties or expression when the gesture continues, and separate voices when lines move independently.
- Audition patches on an exposed entrance, fast figure, register extremes and sustained ending. Listen for attack, color and release solo, then check how the part sits in the ensemble. Check the installed patch, sounding octave and percussion map.

For reductions, transposition, harp technique and difficult instrumental passages, use [the diagnostic guide](references/diagnostics.md).

## Transcribe singing

**Follow each singer separately.** Identify contrasting solo entrances, then follow the timbre, words and pitch into shared passages. Keep each singer on an editable track. Give simultaneous independent harmonies or answers their own lines, even when sung by the same person. Confirm them across changes of harmony. A wide double can sing in unison. Label an inferred backing role without inventing a performer.

**Align the words by ear.** Use matching lyrics, timed karaoke data and part guides as cross-checks. Listen to repeats, brief particles, ad-libs, overlaps and wordless tails. Mark consonant preparation, vowel arrival, changes of pitch within that vowel, closures, breaths and releases. Let the performance determine where syllables connect or separate. Identical vowels can be attacked twice. Adjacent notes can share a syllable.

**Keep text, reading and sound distinct.** Anchor the written lyric at the sung attack. Split long kana strings into timely cues. Keep contracted sounds together and furigana over the corresponding kanji. Print a held syllable once and carry its vowel across the remaining notes. Store the actual pronunciation with the editable note, including sounds that share it. A visible lyric can have a silent vowel, and a pitch change can occur before the next word. Check the page and the moving highlight against what the player sings.

**Choose a natural voice.** Audition comparable singers in the requested engine on the same exposed and difficult phrases. Prefer a comfortable register, clear words and suitable emotional character. Start with stock phrasing. Use the engine’s own controls for local corrections. Check the decoded pitch through the vowel and the duration of each audible sound, especially at register extremes, language boundaries and fast transitions. Preserve expressive contrast without copying every fluctuation in the recording. Test language support by singing a line. Keep phonetic approximations separate from spelling and disclose their limits. Respect the user's choice of engine and voice assets.

For dropped sounds, register errors, pronunciation, phrase edits and decoder comparisons, see [Sung parts and text](references/diagnostics.md#sung-parts-and-text).

## Balance and preserve the performance

- Separate expressive dynamics from mix placement. A masked note can still be played strongly. Compare an exposed return, the solo render and the backing before changing level. Check a chorus as a stack as well as singer by singer. Use the part fader for a consistent imbalance. Investigate isolated jumps at the word or instrument responsible. Set levels by ear without preset gain targets or ratios.
- Put performance choices in the score. Never change global articulation, loudness or synthesis rules to repair a song. If playback support is needed, use an opt-in input and verify unmarked scores retain their sound. Preserve accepted phrase instructions when correcting nearby notes. When a phrase is regenerated, recheck its joins, pronunciation and level against the approved take.
- Keep editable projects symbolic. Store notes, timing, expression, pronunciation, voice selection and supported synthesis instructions. Use shared playback assets and separate audio previews. Keep source and rendered audio outside the score unless an audio-inclusive project was requested.

## Run independent listening rounds

Review each song in multiple rounds before delivery. Keep a requested spot check within its agreed scope.

1. **Start each round with fresh ears.** When delegation is available and permitted, assign a fresh subagent to each song or passage in each round. Give reviewers the source, current render, relevant solo parts, timing anchors and scope. Withhold earlier findings and proposed fixes until they have recorded their own observations. If working alone, make separate passes with earlier notes set aside and disclose that the review was solo.
2. **Cover the scope every round.** Compare the source and current playback in short, overlapping passages as described above. Listen across handoffs, every repeat and the final decay. Vary the starting points between rounds so a pickup near a cut falls inside the next comparison. Have reviewers report what they heard, where it differs by time or measure and part, and any gaps or uncertainty.
3. **Resolve findings by ear.** Replay each reported difference solo and in the mix. Check disagreements against the recording. Keep only supported edits, render the updated score and compare the change with the source and previous take across both joins.
4. **Repeat after corrections.** Give the revised render to a fresh reviewer for another full pass over the affected song or requested passage. A targeted replay of a fix alone cannot close the review. Finish each song when multiple rounds are complete and a full round on its latest render finds no further corrections supported by listening. Report unresolved ambiguities or incomplete coverage.

## Verify the delivered result

- Reopen the delivered file in the target player. Check the printed rhythm, lyrics, edits, playback from the beginning and after seeking, and export as applicable. Listen through the last release. Confirm the expected voices and patches load, the mix plays without clipping and the preview corresponds to that score.
- Check each changed passage against the previous take and the source, including neighboring words, other singers and affected repeats. Rework or revert regressions. Preserve a preferred take when an alternative offers no clear benefit. A successful import, complete text or matching audio checksum alone cannot establish musical accuracy.
- For lengthy or parallel work, keep a brief working note of the current score, passages actually heard, remaining doubts and next check per song. Resume from the last verified take after a follow-up. If a failure recurs, check other exposed instances in scope by ear before applying any fix. Verify the individual file, preview and collection copy agree after replacing a score. Mention when previously imported copies need refreshing.
- Report what was heard and what remains approximate. Distinguish a partial spot check from a full listening pass. If the source, audible playback or intended player was unavailable, state which comparison remains unverified.

## Improve this skill through use

When a verified correction changes a future decision, revise the relevant guidance in place. Record the symptom, how to distinguish causes, the useful correction and its limits. Check a contrasting passage where practical. Replace obsolete or redundant advice. Keep uncertain findings, song names, lyrics, source paths, individual settings and numerical tuning targets out of the skill. Validate edits and exercise changed helpers. Leave the skill unchanged when there is no transferable finding.
