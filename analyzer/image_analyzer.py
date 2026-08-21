from PIL import Image, ImageFilter
import numpy as np


def analyze_image(filepath):

    extension = filepath.rsplit(".", 1)[1].lower()

    # PDF visual analysis will be added later
    if extension == "pdf":

        return {
            "score": 90,
            "blur_score": 0,
            "noise_score": 0,
            "findings": [
                "PDF structure available for document-level analysis.",
                "Advanced visual forensic analysis will be applied to rendered pages."
            ]
        }

    try:

        image = Image.open(filepath).convert("L")

        # ---------------------------------
        # Basic sharpness estimation
        # ---------------------------------

        array = np.asarray(image, dtype=np.float32)

        # Difference between neighboring pixels
        horizontal_difference = np.abs(
            np.diff(array, axis=1)
        )

        vertical_difference = np.abs(
            np.diff(array, axis=0)
        )

        sharpness = (
            horizontal_difference.mean()
            + vertical_difference.mean()
        ) / 2

        blur_score = round(
            min(sharpness * 5, 100),
            2
        )

        # ---------------------------------
        # Noise estimation
        # ---------------------------------

        blurred = image.filter(
            ImageFilter.GaussianBlur(radius=1)
        )

        original_array = np.asarray(
            image,
            dtype=np.float32
        )

        blurred_array = np.asarray(
            blurred,
            dtype=np.float32
        )

        noise = np.std(
            original_array - blurred_array
        )

        noise_score = round(
            min(noise * 3, 100),
            2
        )

        findings = []

        score = 100

        # ---------------------------------
        # Blur check
        # ---------------------------------

        if sharpness < 10:

            score -= 15

            findings.append(
                "Document image appears unusually blurred."
            )

        else:

            findings.append(
                "Document image has acceptable sharpness."
            )

        # ---------------------------------
        # Noise check
        # ---------------------------------

        if noise > 25:

            score -= 10

            findings.append(
                "Unusual image noise detected."
            )

        else:

            findings.append(
                "No excessive image noise detected."
            )

        # ---------------------------------
        # Resolution
        # ---------------------------------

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

        return {

            "score": max(score, 0),

            "blur_score": blur_score,

            "noise_score": noise_score,

            "findings": findings
        }

    except Exception as e:

        return {

            "score": 50,

            "blur_score": 0,

            "noise_score": 0,

            "findings": [
                f"Visual analysis could not be completed: {str(e)}"
            ]
        }