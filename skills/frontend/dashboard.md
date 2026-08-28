# Dashboard Skill

## Purpose

Provide the main operational interface for the Sentinel CCTV Intelligence Platform.

---

## Main Sections

The dashboard should provide:

- system overview
- camera status
- active alerts
- recent events
- AI health
- investigation access

---

## Dashboard Principle

The dashboard is an operational interface.

Do not overload it with every available metric.

Prioritize:

1. alerts
2. camera health
3. recent intelligence
4. investigation shortcuts

---

## System Overview

Show:

- total cameras
- online cameras
- offline cameras
- reconnecting cameras
- active alerts
- recent ANPR observations
- AI processing status

---

## Camera Status

Each camera should show:

- camera name
- camera ID
- status
- FPS where available
- last frame
- AI status

---

## Alert Priority

Active alerts should be visually prominent.

The user should be able to quickly determine:

- what happened
- when
- where
- plate
- alert severity
- current status

---

## Recent Events

Show recent intelligence events.

Possible fields:

- timestamp
- event type
- plate
- camera
- confidence

---

## Navigation

Provide clear navigation to:

- Dashboard
- Cameras
- Alerts
- Investigations
- Watchlists
- System Health

Only expose functions authorized for the current user.

---

## Responsive Design

The dashboard should work on:

- desktop
- laptop
- tablet

Desktop is the primary target.

---

## No Business Logic

Do not implement core intelligence rules in the frontend.

The backend remains authoritative.