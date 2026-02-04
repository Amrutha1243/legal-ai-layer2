def assess_risk(user_query, issue_summary):
    """
    issue_summary can be string OR dict.
    We normalize it to text.
    """

    if isinstance(issue_summary, dict):
        summary_text = " ".join(
            str(v) for v in issue_summary.values()
        )
    else:
        summary_text = str(issue_summary)

    text = f"{user_query or ''} {summary_text}".lower()

    # --- simple risk rules ---
    if "legal action" in text or "notice" in text or "breach" in text:
        return {
            "risk_level": "HIGH",
            "self_solvable": False,
            "reason": "This issue may have serious legal consequences."
        }

    return {
        "risk_level": "LOW",
        "self_solvable": True,
        "reason": "This issue appears manageable without legal escalation."
    }
