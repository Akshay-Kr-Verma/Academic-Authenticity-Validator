import os
import re

import fitz
import pytesseract

from PIL import Image


def extract_pdf_text(filepath):

    text = ""

    try:

        document = fitz.open(filepath)

        for page in document:

            text += page.get_text()

        document.close()

    except Exception:

        text = ""

    return text


def extract_image_text(filepath):

    try:

        image = Image.open(filepath)

        text = pytesseract.image_to_string(image)

        return text

    except Exception:

        return ""


def analyze_document(filepath):

    extension = filepath.rsplit(".", 1)[1].lower()

    if extension == "pdf":

        text = extract_pdf_text(filepath)

        # If PDF contains no selectable text,
        # later we can add OCR rendering.
        if not text.strip():

            text = ""

    else:

        text = extract_image_text(filepath)

    normalized = text.lower()

    findings = []

    score = 100

    # -------------------------
    # Institution detection
    # -------------------------

    institution_keywords = [
        "university",
        "institute",
        "college",
        "academy",
        "school"
    ]

    institution_found = any(
        word in normalized
        for word in institution_keywords
    )

    if institution_found:

        findings.append(
            "Institution-related information detected."
        )

    else:

        score -= 20

        findings.append(
            "Institution information could not be confidently detected."
        )

    # -------------------------
    # Student information
    # -------------------------

    student_keywords = [
        "name",
        "student",
        "candidate",
        "roll",
        "registration",
        "enrollment"
    ]

    student_info_found = sum(
        word in normalized
        for word in student_keywords
    )

    if student_info_found >= 2:

        findings.append(
            "Student identification fields detected."
        )

    else:

        score -= 15

        findings.append(
            "Limited student identification information detected."
        )

    # -------------------------
    # Academic keywords
    # -------------------------

    academic_keywords = [
        "degree",
        "certificate",
        "diploma",
        "bachelor",
        "master",
        "marks",
        "grade",
        "result",
        "semester"
    ]

    academic_matches = sum(
        word in normalized
        for word in academic_keywords
    )

    if academic_matches >= 2:

        findings.append(
            "Academic credential information detected."
        )

    else:

        score -= 15

        findings.append(
            "Academic credential information appears incomplete."
        )

    # -------------------------
    # Date detection
    # -------------------------

    date_pattern = r"\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b"

    dates = re.findall(
        date_pattern,
        text
    )

    if dates:

        findings.append(
            f"Date information detected ({len(dates)} occurrence(s))."
        )

    else:

        score -= 10

        findings.append(
            "No standard date format detected."
        )

    return {

        "score": max(score, 0),

        "text_length": len(text),

        "extracted_text": text[:2000],

        "findings": findings
    }