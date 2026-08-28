# Realtime Updates Skill

## Purpose

Keep operational information current without unnecessary polling.

---

## Possible Technologies

Use the simplest technology supported by the architecture:

- WebSocket
- Server-Sent Events
- short polling

---

## Initial Recommendation

Start with:

REST
+
periodic polling

for non-critical information.

Use WebSocket/SSE where real-time updates materially improve the operator experience.

---

## Realtime Events

Possible updates:

- camera status changed
- new alert
- new intelligence event
- stream failure
- watchlist match

---

## Reliability

The UI must recover after:

- network interruption
- reconnect
- backend restart

---

## No Data Loss

Realtime UI failure must not delete backend events.

The frontend can resynchronize from REST APIs after reconnecting.

---

## Connection State

Display:

CONNECTED
RECONNECTING
DISCONNECTED

where appropriate.