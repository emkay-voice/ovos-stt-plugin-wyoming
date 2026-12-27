# <img src='https://raw.githubusercontent.com/emkay-voice/ovos-stt-plugin-wyoming/main/icon.png' card_color='#00897B' width='50' height='50' style='vertical-align:bottom'/> ovos-stt-plugin-wyoming

Speech recognition for OpenVoiceOS from any
[Wyoming](https://github.com/OHF-Voice/wyoming) server – such as the **Whisper**
app in Home Assistant. If it runs there already, OpenVoiceOS doesn't need a
model of its own.

> **Alpha** – new, and tried with Home Assistant's own Whisper.

```
pip install --pre ovos-stt-plugin-wyoming
```

Then tell OpenVoiceOS to use it, and where the server is, in the control panel or
[in a file](#without-the-control-panel).

**Home Assistant's own app** keeps its port closed to the network. Open it under
the app's *Configuration → Network*. Another app in the same Home Assistant
reaches it as it is, at `core-whisper`.

The voice is a plugin of its own:
[ovos-tts-plugin-wyoming](https://github.com/emkay-voice/ovos-tts-plugin-wyoming).
For the other way – OpenVoiceOS' speech in Home Assistant – see
[wyoming-ovos-stt](https://github.com/OpenVoiceOS/wyoming-ovos-stt).

Made for [Emkay Home](https://github.com/emkay-voice/emkay-home), and works on any OVOS.

## Without the control panel

The settings are in `~/.config/mycroft/mycroft.conf`, under `stt` → `ovos-stt-plugin-wyoming`:

| Setting | Default | What it does |
|---|---|---|
| `host` | `"127.0.0.1"` | Where the server is |
| `port` | `10300` | Whisper is usually on 10300 |
| `model` | not set | One of the server's models, when it has more than one. Not set: the server's own choice |
| `timeout` | `30` | Seconds to wait for an answer |

For example, a server on another machine:

```json
{
  "stt": {
    "module": "ovos-stt-plugin-wyoming",
    "ovos-stt-plugin-wyoming": {
      "host": "192.168.1.10"
    }
  }
}
```

`module` is what makes OpenVoiceOS use the plugin. If `mycroft.conf` already has an `stt` part,
change it there. Restart OpenVoiceOS afterwards.

## Questions and ideas

Ask, share an idea or show what you made in [Smart home](https://github.com/orgs/emkay-voice/discussions/categories/smart-home) in Emkay's discussions – reading needs no account. Something that doesn't work goes in this repo's [issues](https://github.com/emkay-voice/ovos-stt-plugin-wyoming/issues).

## License

Apache-2.0. Made by [emkay-voice](https://github.com/emkay-voice), maintained by Andreas Lorensen.
