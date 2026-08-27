# OCR Skill

## Purpose

Recognize characters from license-plate crops.

---

## Input

OCR receives:

preprocessed plate image

---

## Output

OCR should provide:

- raw text
- confidence
- character-level information where available
- processing metadata

---

## OCR Abstraction

Do not tightly couple the application to one OCR engine.

Use an abstraction:

PlateOCR
    ├── recognize(image)
    └── health()

This allows OCR engines to be replaced later.

---

## Character Set

Indian vehicle plates generally use:

- Latin alphabet
- Arabic numerals

The OCR configuration should focus on expected plate characters.

---

## OCR Restrictions

Do not assume every alphanumeric OCR result is a valid Indian vehicle registration.

OCR output requires validation/normalization.

---

## Confidence

Preserve OCR confidence.

Do not report a low-confidence OCR result as highly reliable.

---

## Character Confusion

Common OCR confusion may occur between visually similar characters.

Examples may include:

O / 0
I / 1
B / 8
S / 5

Do not blindly replace characters.

Use plate-format rules and context where justified.

---

## OCR Failure

OCR may produce:

- empty text
- partial text
- invalid text
- low confidence

These are valid outcomes.

Do not fabricate a plate number.

---

## Multiple OCR Attempts

The system may perform OCR on multiple observations of the same track.

Later aggregation may select the strongest consistent result.

---

## Testing

Test:

- clear plate
- blurred plate
- partial plate
- low confidence
- empty OCR
- character confusion
- different plate formats