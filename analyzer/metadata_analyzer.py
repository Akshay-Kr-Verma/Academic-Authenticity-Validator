import os
from PIL import Image


def analyze_metadata(filepath):

    findings = []

    score = 100

    extension = filepath.rsplit(".", 1)[1].lower()

    file_size = os.path.getsize(filepath)

    if file_size < 5000:

        score -= 15

        findings.append(
            "Document file size is unusually small."
        )

    else:

        findings.append(
            "Document contains a reasonable amount of file data."
        )

    if extension in ["jpg", "jpeg", "png"]:

        try:

            image = Image.open(filepath)

            width, height = image.size

            if width < 500 or height < 500:

                score -= 15

                findings.append(
                    "Document resolution is relatively low."
                )

            else:

                findings.append(
                    "Document resolution is acceptable."
                )

            metadata = image.getexif()

            if metadata:

                findings.append(
                    "Embedded image metadata detected."
                )

            else:

                findings.append(
                    "No embedded EXIF metadata detected."
                )

        except Exception:

            score -= 5

            findings.append(
                "Image metadata could not be fully inspected."
            )

    else:

        findings.append(
            "PDF metadata analysis available at file level."
        )

    return {

        "score": max(score, 0),

        "file_size": file_size,

        "file_type": extension.upper(),

        "findings": findings
    }