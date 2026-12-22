# <img src='icon.png' card_color='#00897B' width='50' height='50' style='vertical-align:bottom'/> ovos-plugin-wyoming

Speech recognition and voice for OpenVoiceOS from any
[Wyoming](https://github.com/OHF-Voice/wyoming) server – such as the **Whisper**
and **Piper** apps in Home Assistant. If they run there already, OpenVoiceOS
doesn't need models of its own.

```
pip install ovos-plugin-wyoming
```

Two plugins in one package, `ovos-stt-plugin-wyoming` and `ovos-tts-plugin-wyoming`:

```json
"stt": {
  "module": "ovos-stt-plugin-wyoming",
  "ovos-stt-plugin-wyoming": {"host": "192.168.1.10", "port": 10300}
},
"tts": {
  "module": "ovos-tts-plugin-wyoming",
  "ovos-tts-plugin-wyoming": {"host": "192.168.1.10", "port": 10200, "voice": "da_DK-talesyntese-medium"}
}
```

| | | |
|---|---|---|
| `host`, `port` | both | where the server is. Whisper is usually on 10300, Piper on 10200 |
| `timeout` | both | seconds to wait for an answer (30) |
| `model` | stt | one of the server's models, when it has more than one |
| `voice` | tts | one of the server's voices. Without it: the server's first for the language |

**Home Assistant's own apps** keep their ports closed to the network. Open them
under the app's *Configuration → Network*. Another app in the same Home Assistant
reaches them as they are, at `core-whisper` and `core-piper`.

For the other way – OpenVoiceOS' speech in Home Assistant – see
[wyoming-ovos-stt](https://github.com/OpenVoiceOS/wyoming-ovos-stt) and
[wyoming-ovos-tts](https://github.com/OpenVoiceOS/wyoming-ovos-tts).

Made for [Emkay Home](https://github.com/emkay-voice/emkay-home), and works on any OVOS.

## Questions and ideas

Ask, share an idea or show what you made in [Smart home](https://github.com/orgs/emkay-voice/discussions/categories/smart-home) in Emkay's discussions – reading needs no account. Something that doesn't work goes in this repo's [issues](https://github.com/emkay-voice/ovos-plugin-wyoming/issues).

## License

Apache-2.0. Made by [emkay-voice](https://github.com/emkay-voice), maintained by Andreas Lorensen.
