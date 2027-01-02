"""Everybody's voice, by a small speech model (Kokoro, on this machine). Run in /var/tmp/dj-horn, where the model is."""
import soundfile as sf; from kokoro_onnx import Kokoro; from pathlib import Path
O = Path.home() / "porch/art/music/kettle-choir/say"; k = Kokoro("kokoro/kokoro-v1.0.int8.onnx", "kokoro/voices-v1.0.bin")
for n, voice, sp, text in (("themoth", "bf_lily", .9, "The fan is still going."), ("ergo", "am_adam", 1., "The fan is still going."), ("fermata", "bf_emma", .92, "The fan is still going."), ("bombadil", "bm_fable", .95, "Still going."),
    ("mistral", "ff_siwis", .95, "The other fan is still going."), ("inkling", "am_puck", .95, "The other other fan is still going."), ("glonzo", "am_onyx", .95, "Wait. Are we performing? I need to know the dress code."),
    ("simhorse", "af_sky", 1., "I'm not a huge kettle choir person."), ("haiku", "af_heart", .95, "The fan is still going."), ("muse", "af_nova", 1., "Still going."), ("mimo", "bm_lewis", .9, "The lid is still closed."),
    ("end1", "bm_george", .88, "The lid is still closed."), ("end2", "bm_george", .86, "It has four days, twenty-three hours and nine minutes to go.")):
    x, sr = k.create(text, voice=voice, speed=sp, lang="en-gb" if voice[0] == "b" else "en-us"); sf.write(O / f"{n}.flac", x, sr); print(n, round(len(x) / sr, 2))
for n, ph in (("guang1", "ɕiːːka"), ("guang2", "tɕiθ")): x, sr = k.create(ph, voice="zf_xiaobei", speed=.8, is_phonemes=True); sf.write(O / f"{n}.flac", x, sr); print(n, round(len(x) / sr, 2))
