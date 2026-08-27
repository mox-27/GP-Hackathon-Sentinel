# CCTV Streaming Engineering Skill

## Purpose

Provide reliable engineering practices for CCTV stream ingestion.

## Supported Inputs

- RTSP
- HLS
- WebRTC

## RTSP

Use TCP transport for Sentinel RTSP processing.

Requirements:

- connection timeout
- reconnect
- controlled retry
- decoder error handling
- stream health
- PTS preservation

## Metadata

Never assume the declared:

- codec
- resolution
- FPS
- bitrate

is authoritative.

Probe the actual stream where possible.

## Frame Pipeline

Input
→ Decoder
→ Timestamp Preservation
→ Frame
→ Processing Queue

## Failure Handling

Never allow one camera failure to terminate the service.

Camera state:

CONNECTED
CONNECTING
DISCONNECTED
RECONNECTING
ERROR

## Performance

Measure:

- FPS
- latency
- dropped frames
- queue depth
- CPU
- GPU
- memory
- network bandwidth

Optimize only after measuring.

## Security

Never log:

- credentials
- authentication tokens
- sensitive stream credentials

Use environment variables for secrets.