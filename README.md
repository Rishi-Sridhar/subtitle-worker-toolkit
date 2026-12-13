# Subtitle Worker Toolkit

Subtitle Worker automates subtitle review, acquisition, and generation for a NAS media workflow. A NAS worker and dashboard manage jobs, while a native Windows process runs faster-whisper on a GPU behind a restricted HTTPS gateway.

[Architecture and setup](docs/architecture.md) · [Synthetic workflow demo](demo/index.html)

![Subtitle Worker dashboard showing synthetic worker and gateway telemetry](docs/images/web.png)

## What the project implements

- Intake from Storage Director completed imports, plus manual review and retry.
- Subtitle provider lookup, embedded-track detection, and faster-whisper generation when a provider result is unavailable.
- Durable job and publication state on the NAS, with a separate publisher and dashboard telemetry.
- Native Windows startup and watchdog tasks, a certificate-verified HTTPS gateway, and a loopback inference service.
- An Android client for review, status, and mobile notifications when configured.

## Try the subtitle checker

Use Python 3.10 or newer. The script checks SRT sequence numbers and timing and accepts an optional UTF-8 BOM.

```sh
python scripts/check_srt.py examples/sample.srt
```

See the [deployment and troubleshooting guide](docs/architecture.md) for required services, certificate trust and startup order. [Mobile workflow preview](docs/images/mobile.png) · [MIT license](LICENSE)

