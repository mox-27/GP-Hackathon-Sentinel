# Object Tracking Skill

## Purpose

Define tracking of detected vehicles within an individual CCTV stream.

Tracking provides temporal continuity between detections.

---

## Detection vs Tracking

Detection answers:

"What objects are visible in this frame?"

Tracking answers:

"Is this the same detected object that appeared in previous frames?"

Do not confuse tracker IDs with vehicle identities.

---

## Pipeline

Frame
    ↓
Object Detection
    ↓
Detected Objects
    ↓
Tracker
    ↓
Tracked Objects

---

## Track Object

A tracked object should contain:

- track_id
- camera_id
- stream_session_id
- class_name
- bbox
- confidence
- first_seen
- last_seen
- frame_count
- tracking_state

---

## Track ID

A track ID is:

LOCAL TO A CAMERA + STREAM SESSION

It must NOT be treated as:

- license plate
- global vehicle ID
- person identity

Example:

Camera 6
Track 42

does not mean:

Vehicle = 42

---

## Stream Session

Tracking state must be associated with a stream session.

If:

Camera
    ↓
Disconnect
    ↓
Reconnect

do not blindly continue the previous tracker state.

Start/reset tracking state appropriately for the new stream session.

---

## Track Lifecycle

Recommended states:

NEW
ACTIVE
LOST
ENDED

Example:

NEW
 ↓
ACTIVE
 ↓
LOST
 ↓
ENDED

---

## Lost Tracks

A temporary missed detection should not immediately terminate a track.

Use configurable tracking parameters.

The exact values must be validated against real Sentinel footage.

---

## Camera Isolation

Tracker state must be isolated per camera.

Never allow:

Camera 6 Track 10

to accidentally interact with:

Camera 13 Track 10

Track IDs are not globally unique unless explicitly designed that way.

---

## Cross-Camera Tracking

Do NOT implement cross-camera identity in this phase.

Cross-camera correlation belongs to the later event/correlation phase.

The primary future identity signal will be ANPR/license plate information.

---

## Evidence

A tracked object may reference:

- source frame
- timestamp
- bounding box
- camera
- stream session

Do not store entire video streams in the tracker.

---

## Performance

Tracking must not become an unbounded memory consumer.

Remove ended tracks.

Do not retain complete frame histories unnecessarily.

---

## Testing

Test:

- new track
- continuing track
- temporary lost detection
- track termination
- camera isolation
- stream-session reset
- multiple simultaneous objects
- different object classes

---

## Important Rule

Never use:

track_id

as the vehicle's permanent identity.

A future vehicle identity may be:

plate_number

supported by additional evidence.