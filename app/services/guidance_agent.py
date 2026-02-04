def generate_guidance(legal_domain: str, risk: dict):
    risk_level = risk["risk_level"]

    if risk_level == "HIGH":
        return {
            "guidance": [
                "Do not take immediate action without professional legal help",
                "Preserve all emails, messages, and documents related to this issue",
                "Avoid signing or agreeing to anything under pressure"
            ],
            "note": "This issue involves high legal risk."
        }

    if risk_level == "MEDIUM":
        return {
            "guidance": [
                "Carefully review any agreements or communications involved",
                "Document all interactions related to the issue",
                "Consider consulting a lawyer if the issue escalates"
            ],
            "note": "You may be able to handle this, but caution is advised."
        }

    return {
        "guidance": [
            "Understand the situation clearly before acting",
            "Follow standard legal procedures if applicable",
            "Seek clarification if anything is unclear"
        ],
        "note": "This appears to be a low-risk legal query."
    }
