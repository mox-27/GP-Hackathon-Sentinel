# Plate Preprocessing Skill

## Purpose

Prepare detected license-plate crops for OCR.

---

## Pipeline

Plate Crop
    ↓
Resize
    ↓
Color Conversion
    ↓
Contrast Adjustment
    ↓
Noise Reduction
    ↓
Optional Sharpening
    ↓
OCR Input

---

## Principle

Preprocessing must improve OCR reliability without creating artificial characters.

Do not aggressively manipulate the image.

---

## Preserve Original

Always retain the original plate crop reference where practical.

Preprocessed images are derived representations.

Do not replace the original evidence image with a modified version.

---

## Resize

Small plates may need upscaling before OCR.

The scaling factor must be configurable.

Do not assume a single optimal scale.

---

## Perspective

If the plate is significantly angled, perspective correction may be applied.

Only apply correction when the transformation is justified by the detected geometry.

---

## Grayscale

OCR may benefit from grayscale conversion.

Do not assume grayscale is always superior.

Benchmark if needed.

---

## Thresholding

Possible techniques:

- adaptive thresholding
- binary thresholding

Use carefully.

Poor thresholding can remove characters.

---

## Contrast

Contrast enhancement may improve OCR on low-quality plates.

Avoid extreme enhancement.

---

## Testing

Evaluate preprocessing on:

- day
- night
- low light
- glare
- motion blur
- oblique plates
- dirty plates