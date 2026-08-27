# Plate Normalization Skill

## Purpose

Convert OCR output into a consistent representation while preserving the original OCR result.

---

## Two Values

Always distinguish:

raw_plate_text

and:

normalized_plate_text

Example:

Raw:

" GJ 01 AB 1234 "

Normalized:

"GJ01AB1234"

---

## Normalization

Possible operations:

- trim whitespace
- uppercase letters
- remove formatting spaces
- remove clearly irrelevant separators

Do not perform aggressive character substitutions automatically.

---

## Preserve Raw OCR

Never discard the original OCR result.

Store:

raw_plate_text

for diagnostics.

---

## Format Validation

Indian registration formats vary.

Do not assume a single rigid pattern for every plate.

Validation should identify:

VALID
POSSIBLY_VALID
INVALID
UNKNOWN

where appropriate.

---

## Character Rules

Expected characters:

A-Z
0-9

Do not silently replace ambiguous characters unless a justified rule exists.

---

## Confidence

Normalization must not artificially increase confidence.

Example:

OCR confidence:

0.61

must not become:

0.95

because the string matches a plate pattern.

Format validity and recognition confidence are separate signals.

---

## Testing

Test:

GJ01AB1234
GJ 01 AB 1234
gj01ab1234
partial plates
invalid strings
empty strings
ambiguous characters