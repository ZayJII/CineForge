from __future__ import annotations

import tempfile
import unittest
import wave
from pathlib import Path

from generate_evaluation_media import make_audio, make_frame, sha256


class EvaluationMediaGeneratorTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)

    def tearDown(self) -> None:
        self.temp.cleanup()

    def test_pgm_frame_has_valid_header_and_pixel_payload(self) -> None:
        path = self.root / "frame.pgm"
        make_frame(path, "ARCHIVE 04", "AUTHORIZED ACCESS")
        data = path.read_bytes()
        header = b"P5\n640 360\n255\n"
        self.assertTrue(data.startswith(header))
        self.assertEqual(len(data) - len(header), 640 * 360)

    def test_lamp_state_changes_pixel_values(self) -> None:
        on_path, off_path = self.root / "on.pgm", self.root / "off.pgm"
        make_frame(on_path, "BOOTH ACTIVE", "CASSETTE PLAYING", light_on=True)
        make_frame(off_path, "BOOTH ACTIVE", "CASSETTE PLAYING", light_on=False)
        header = b"P5\n640 360\n255\n"
        on_data, off_data = on_path.read_bytes()[len(header):], off_path.read_bytes()[len(header):]
        index = 220 * 640 + 400
        self.assertGreater(on_data[index], off_data[index])

    def test_wav_click_begins_at_one_second_in_two_second_file(self) -> None:
        path = self.root / "click.wav"
        make_audio(path)
        with wave.open(str(path), "rb") as audio:
            self.assertEqual(audio.getframerate(), 16000)
            self.assertEqual(audio.getnchannels(), 1)
            self.assertAlmostEqual(audio.getnframes() / audio.getframerate(), 2.0, places=2)
            samples = audio.readframes(audio.getnframes())
        self.assertEqual(samples[:2], b"\x00\x00")
        click_index = 16000 + 800
        self.assertNotEqual(samples[click_index * 2:click_index * 2 + 2], b"\x00\x00")

    def test_sha256_is_repeatable(self) -> None:
        path = self.root / "data.bin"
        path.write_bytes(b"cineforge")
        self.assertEqual(sha256(path), sha256(path))


if __name__ == "__main__":
    unittest.main()
