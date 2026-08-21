def calculate_score(
    document_result,
    image_result,
    metadata_result
):

    document_score = document_result["score"]

    image_score = image_result["score"]

    metadata_score = metadata_result["score"]

    # -----------------------------------
    # Weighted authenticity score
    # -----------------------------------

    final_score = (
        document_score * 0.50
        + image_score * 0.30
        + metadata_score * 0.20
    )

    final_score = round(
        max(0, min(100, final_score))
    )

    # -----------------------------------
    # Classification
    # -----------------------------------

    if final_score >= 85:

        status = "HIGH CONFIDENCE"

        severity = "LOW"

    elif final_score >= 65:

        status = "NEEDS REVIEW"

        severity = "MEDIUM"

    else:

        status = "SUSPICIOUS"

        severity = "HIGH"

    # -----------------------------------
    # Collect findings
    # -----------------------------------

    findings = []

    findings.extend(
        document_result["findings"]
    )

    findings.extend(
        image_result["findings"]
    )

    findings.extend(
        metadata_result["findings"]
    )

    # -----------------------------------
    # Recommendations
    # -----------------------------------

    if final_score >= 85:

        recommendation = (
            "Document appears consistent with an authentic "
            "academic credential. Automated verification passed."
        )

    elif final_score >= 65:

        recommendation = (
            "Document contains some inconsistencies. "
            "Manual verification by the issuing institution is recommended."
        )

    else:

        recommendation = (
            "Multiple anomalies were detected. "
            "Do not accept the credential without manual verification."
        )

    return {

        "score": final_score,

        "status": status,

        "severity": severity,

        "findings": findings,

        "recommendation": recommendation
    }