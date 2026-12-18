"""Exercise the comparison CLI using temporary stereo recordings."""

import subprocess
import sys
import tempfile
import unittest
import wave
from array import array
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "skills/music-transcription/scripts/compare.py"
RATE = 44100


def frame(seconds):
    return round(seconds * RATE)


def write_take(path, offset, amplitude):
    # The quieter repeat makes per-excerpt normalization audible and measurable.
    audio = array("h", [0]) * (RATE * 2)
    for time, level in [(0.1, amplitude), (0.6, amplitude // 2)]:
        start = frame(time + offset)
        for i in range(start, start + frame(0.01)):
            audio[2 * i] = level
            audio[2 * i + 1] = -level
    if sys.byteorder != "little":
        audio.byteswap()
    with wave.open(str(path), "wb") as stream:
        stream.setparams((2, 2, RATE, 0, "NONE", ""))
        stream.writeframes(audio.tobytes())


class CompareTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.output = self.root / "preview.wav"
        write_take(self.root / "source.wav", 0, 3000)
        write_take(self.root / "revision.wav", 0.03, 6000)
        write_take(self.root / "old take.wav", -0.05, 12000)

    def compare(self, *options, valid=True):
        command = [
            sys.executable, str(SCRIPT), "source.wav", "revision.wav",
            "--offset", "0.03", "--at", "0", "0.5", "--duration", "0.2",
            "--out", str(self.output), *options,
        ]
        result = subprocess.run(command, cwd=self.root, capture_output=True, text=True)
        if valid:
            self.assertEqual(result.returncode, 0, result.stderr)
        else:
            self.assertNotEqual(result.returncode, 0, result.stdout)
        return result

    def check_audio(self, levels):
        with wave.open(str(self.output), "rb") as stream:
            self.assertEqual(stream.getparams()[:3], (2, 2, RATE))
            audio = array("h", stream.readframes(stream.getnframes()))
        if sys.byteorder != "little":
            audio.byteswap()
        left, right = audio[::2], audio[1::2]
        # Both takes must keep their first attack aligned, even when a render
        # starts late and the first window needs a silent lead-in.
        cursor = 0
        for repeat in range(2):
            if repeat:
                cursor += frame(0.9)
            for index, level in enumerate(levels):
                if index:
                    cursor += frame(0.35)
                clip = left[cursor:cursor + frame(0.2)]
                self.assertAlmostEqual(max(clip), level / (repeat + 1), delta=1)
                if level:
                    attack = next(i for i, value in enumerate(clip) if value)
                    self.assertEqual(attack, frame(0.1))
                    self.assertEqual(right[cursor + attack], -clip[attack])
                cursor += frame(0.2)
        self.assertEqual(cursor, len(left))

    def test_two_takes_keep_the_quieter_repeat(self):
        self.compare()
        self.check_audio([3000, 3000])

    def test_three_takes_in_playback_order_with_independent_offsets(self):
        self.compare("--previous", "old take.wav", "--previous-offset", "-0.05", "--raw")
        self.check_audio([3000, 12000, 6000])

    def test_previous_take_inherits_the_render_offset(self):
        self.compare("--previous", "revision.wav", "--raw")
        self.check_audio([3000, 6000, 6000])

    def test_silent_take_does_not_mute_other_recordings(self):
        write_take(self.root / "silent.wav", 0, 0)
        self.compare("--previous", "silent.wav")
        self.check_audio([3000, 0, 6000])

    def test_previous_offset_needs_a_previous_take(self):
        result = self.compare("--previous-offset", "0", valid=False)
        self.assertIn("requires --previous", result.stderr)
        self.assertFalse(self.output.exists())

    def test_existing_output_is_preserved(self):
        self.output.write_bytes(b"keep this")
        self.compare(valid=False)
        self.assertEqual(self.output.read_bytes(), b"keep this")


if __name__ == "__main__":
    unittest.main()
