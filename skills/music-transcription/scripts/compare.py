#!/usr/bin/env python3
"""Make a stereo WAV alternating the reference, optional previous take and current render at each selected time."""
import argparse
from array import array
import math
from pathlib import Path
import subprocess
import sys
import wave

RATE = 44100
CHANNELS = 2


def excerpt(path, start, duration):
    # A trimmed render may start after the source pickup. Preserve the missing
    # lead-in so the first shared attack stays in the same place in every clip.
    count = round(duration * RATE) * CHANNELS
    lead = round(max(0, -start) * RATE) * CHANNELS
    cmd = [
        "ffmpeg", "-nostdin", "-v", "error", "-protocol_whitelist", "file,pipe",
        "-ss", str(max(0, start)), "-i", str(path.resolve()), "-t", str(duration),
        "-map", "0:a:0", "-ar", str(RATE), "-ac", str(CHANNELS), "-f", "f32le", "-",
    ]
    data = subprocess.run(cmd, check=True, stdout=subprocess.PIPE).stdout
    samples = array("f", data)
    if sys.byteorder != "little":
        samples.byteswap()
    if not samples:
        raise ValueError(f"No audio in {path.name} at {start:g} s")
    if lead:
        print(f"{path.name} starts {-start:g} s into this excerpt. Padding the lead-in with silence.")
        samples = array("f", [0]) * lead + samples
    if len(samples) < count:
        gap = (count - len(samples)) / (RATE * CHANNELS)
        if gap > 0.001:
            print(f"{path.name} ends {gap:.3f} s early here. Padding with silence.")
        samples.extend(array("f", [0]) * (count - len(samples)))
    elif len(samples) > count:
        del samples[count:]
    power = sum(x * x for x in samples) / count
    if not math.isfinite(power):
        raise ValueError(f"Non-finite samples in {path.name}")
    return samples, power, max(map(abs, samples))


def db(x):
    return f"{20 * math.log10(x):+.1f}" if x else "-inf"


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("reference", type=Path)
    cli.add_argument("render", type=Path)
    cli.add_argument("--previous", type=Path, help="Earlier take to play between the reference and render")
    cli.add_argument("--previous-offset", type=float, help="Previous take event time minus reference time (defaults to --offset)")
    cli.add_argument("--at", nargs="+", type=float, required=True, help="Reference start times in seconds")
    cli.add_argument("--offset", type=float, default=0, help="Render event time minus reference event time in seconds")
    cli.add_argument("--duration", type=float, default=6, help="Seconds per excerpt")
    cli.add_argument("--raw", action="store_true", help="Preserve relative levels across files instead of matching selection RMS")
    cli.add_argument("--levels", action="store_true", help="Show level measurements for troubleshooting")
    cli.add_argument("--out", type=Path, required=True, help="New WAV file")
    args = cli.parse_args()
    if args.out.suffix.lower() != ".wav" or args.out.exists():
        cli.error("--out must name a new .wav file")
    if args.previous_offset is not None and args.previous is None:
        cli.error("--previous-offset requires --previous")
    takes = [("reference", args.reference, 0.0)]
    if args.previous is not None:
        previous_offset = args.offset if args.previous_offset is None else args.previous_offset
        takes.append(("previous", args.previous, previous_offset))
    takes.append(("render", args.render, args.offset))

    if not all(path.is_file() for _, path, _ in takes):
        cli.error("Supply local audio files")
    if not math.isfinite(args.duration) or args.duration < 1 / RATE:
        cli.error("Choose a positive duration of at least one sample")
    if any(not math.isfinite(t) or t < 0 for t in args.at):
        cli.error("Choose nonnegative reference start times")

    clips = []
    powers = [0.0] * len(takes)
    peaks = [0.0] * len(takes)
    for t in args.at:
        for i, (label, path, offset) in enumerate(takes):
            start = t + offset
            if not math.isfinite(start) or (start < 0 and round(-start * RATE) >= round(args.duration * RATE)):
                cli.error(f"Choose an offset that includes audio from the {label}")
            samples, power, peak = excerpt(path, start, args.duration)
            clips.append(samples)
            powers[i] += power
            peaks[i] = max(peaks[i], peak)
            if args.levels:
                print(f"{'ABC'[i]} {label:>9} {start:9.3f} s    RMS {db(math.sqrt(power)):>6} dBFS    peak {db(peak):>6} dBFS")

    # One gain per recording preserves the contrast between soft and loud
    # sections. Silence in one recording must never mute the other.
    gains = [1.0] * len(takes)
    if not args.raw and min(powers) > 0:
        gains = [math.sqrt(min(powers) / power) for power in powers]
    elif not args.raw:
        print("Silent selection. Keeping the raw difference.")
    peak = max(g * p for g, p in zip(gains, peaks))
    trim = 0.95 / peak if peak > 0.95 else 1.0
    if args.levels:
        print("Preview gains in dB   ", "    ".join(
            f"{label} {db(gain * trim)}" for (label, _, _), gain in zip(takes, gains)
        ))
    with args.out.open("xb") as stream, wave.open(stream, "wb") as out:
        out.setparams((CHANNELS, 2, RATE, 0, "NONE", "not compressed"))
        for i, clip in enumerate(clips):
            if i:
                gap = 0.35 if i % len(takes) else 0.9
                out.writeframes(bytes(round(gap * RATE) * CHANNELS * 2))
            scale = gains[i % len(takes)] * trim * 32767
            pcm = array("h", (round(x * scale) for x in clip))
            if sys.byteorder != "little":
                pcm.byteswap()
            out.writeframes(pcm.tobytes())


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.CalledProcessError, wave.Error) as exc:
        sys.exit(str(exc))
