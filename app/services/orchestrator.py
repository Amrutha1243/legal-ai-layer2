from app.services.query_agent import handle_query_only
from app.services.risk_agent import assess_risk
from app.services.guidance_agent import generate_guidance
from app.services.lawyer_agent import recommend_lawyers
from app.services.document_agent import (
    classify_document,
    summarize_document,
    extract_actions
)


def orchestrate(request):
    

    # -------------------------------
    # DOCUMENT-BASED FLOW (STEP 6–10)
    # -------------------------------
    if request.document_text is not None and request.document_text.strip() != "":

        document_result = classify_document(request.document_text)

        summary = summarize_document(
            request.document_text,
            document_result["document_type"]
        )

        actions = extract_actions(
            request.document_text,
            document_result["document_type"]
        )

        # Create risk context from document
        risk_text = document_result["document_type"] + " " + " ".join(actions)

        risk_result = assess_risk(
            risk_text,
            summary["what_it_means_for_you"]
        )

        response = {
            "mode": "document_based",
            "understanding": {
                "document_type": document_result["document_type"],
                "summary": summary
            },
            "actions": actions,
            "risk": risk_result,
            "guidance": {
                "note": "Follow the document terms carefully and do not ignore obligations."
            },
            "lawyer_recommendation": {},
            "meta": {
                "generated_by": "Layer-2 User Intelligence",
                "confidence": "high"
            }
        }

        # Lawyer escalation if needed
        if not risk_result["self_solvable"] and request.user_location:
            lawyers = recommend_lawyers(
                document_result["document_type"].replace(" Agreement", " Law"),
                request.user_location
            )

            response["lawyer_recommendation"] = {
                "required": True,
                "reason": "This document involves high legal risk",
                "lawyers": lawyers
            }

        return response

    # -------------------------------
    # QUERY-ONLY FLOW (STEP 10)
    # -------------------------------
    query_result = handle_query_only(request.user_query)

    risk_result = assess_risk(
        request.user_query,
        query_result["issue_summary"]
    )

    guidance_result = generate_guidance(
        query_result["legal_domain"],
        risk_result
    )

    response = {
        "mode": "query_only",
        "understanding": {
            "legal_domain": query_result["legal_domain"],
            "issue_summary": query_result["issue_summary"]
        },
        "actions": query_result["user_actions"],
        "risk": risk_result,
        "guidance": guidance_result,
        "lawyer_recommendation": {},
        "meta": {
            "generated_by": "Layer-2 User Intelligence",
            "confidence": "medium"
        }
    }

    if not risk_result["self_solvable"] and request.user_location:
        lawyers = recommend_lawyers(
            query_result["legal_domain"],
            request.user_location
        )

        response["lawyer_recommendation"] = {
            "required": True,
            "reason": "This issue involves high legal risk",
            "lawyers": lawyers
        }

    return response
