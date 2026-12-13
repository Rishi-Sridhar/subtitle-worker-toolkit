# Architecture and setup

~~~mermaid
flowchart LR
    Director["Storage Director completed feed"] --> NAS["NAS worker and SQLite job queue"]
    Providers["Subtitle providers"] --> NAS
    NAS --> Publish["NAS publisher"]
    NAS --> Dashboard["Web dashboard and Android"]
    NAS --> Gateway["Restricted HTTPS gateway on Windows"]
    Gateway --> Whisper["Loopback faster-whisper process"]
    Whisper --> GPU["NVIDIA GPU and local model"]
~~~

## Requirements

- A NAS capable of running the worker, dashboard, and an independent publisher, with private persistent storage for the queue.
- Windows with a compatible NVIDIA driver, Python, a separately maintained faster-whisper environment and model weights. Use the CUDA libraries required by your selected CTranslate2 version.
- HTTPS certificate and trust material, plus an operator-supplied machine token. Use external OIDC and Firebase settings only when the deployment enables those features.

## Deployment order

1. Establish the Windows model service on loopback. Validate a small synthetic speech sample locally.
2. Set up TLS on the Windows gateway and restrict network access to the NAS. Check its certificate from the NAS.
3. Configure NAS media mounts as read-only for the worker and supply a separate publication identity for the output path.
4. Connect Storage Director's completed-import feed using a scoped read credential. Verify admission and deduplication with a scratch run before enabling scheduled automation.
5. Point the web dashboard and Android build at the authenticated service ingress. Verify readiness and job status before exposing the interface.

## Troubleshooting

- Gateway unavailable. Check the startup and watchdog state, the NAS firewall allowlist, and that the certificate matches the configured gateway name.
- GPU inference unavailable. Verify the driver, CTranslate2 runtime, model weights and CUDA library versions from the Windows account that runs the task.
- Completed jobs with no subtitle. Check the publisher queue, scoped destination write access and whether the staged file passes the SRT checker.

