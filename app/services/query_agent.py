def handle_query_only(user_query: str):
    # Step 1: Identify legal domain (temporary rule-based)
    domain = "Employment Law" if "resign" in user_query.lower() else "General Law"

    # Step 2: Issue understanding
    issue_summary = f"You are facing a legal issue related to {domain.lower()}."

    # Step 3: User actions (basic for now)
    user_actions = [
        "Collect all relevant documents or communications",
        "Do not take immediate action without understanding your rights"
    ]

    return {
        "legal_domain": domain,
        "issue_summary": issue_summary,
        "user_actions": user_actions
    }
