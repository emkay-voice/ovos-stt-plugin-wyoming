"""ovos-stt-plugin-wyoming: a Wyoming server hears, such as Home Assistant's Whisper."""
from ovos_plugin_manager.templates.stt import STT
from ovos_utils import classproperty

from .client import Wyoming, tag

RATE, WIDTH = 16000, 2
CHUNK = RATE * WIDTH // 5       # a fifth of a second


class WyomingSTT(STT):
    """"stt": {"module": "ovos-stt-plugin-wyoming", "ovos-stt-plugin-wyoming": {"host": …, "port": 10300}}

    model: one of the server's, when it has more than one. timeout: seconds to wait for what was heard.
    """

    def __init__(self, config=None):
        super().__init__(config=config)
        self.host = self.config.get("host") or "127.0.0.1"
        self.port = int(self.config.get("port") or 10300)
        self.timeout = float(self.config.get("timeout") or 30)

    def execute(self, audio, language=None) -> str:
        # Whisper and the others name a language by itself: da, not da-DK
        ask = {"language": tag(language or self.lang).split("-")[0]}
        if self.config.get("model"):
            ask["name"] = self.config["model"]
        fmt = {"rate": RATE, "width": WIDTH, "channels": 1}
        pcm = audio.get_raw_data(convert_rate=RATE, convert_width=WIDTH)
        with Wyoming(self.host, self.port, self.timeout) as w:
            w.send("transcribe", ask)
            w.send("audio-start", fmt)
            for i in range(0, len(pcm), CHUNK):
                w.send("audio-chunk", fmt, pcm[i:i + CHUNK])
            w.send("audio-stop")
            return (w.wait("transcript").get("text") or "").strip()

    @classproperty
    def available_languages(cls) -> set:
        # the server's to say, and it isn't known before there is one
        return set()
