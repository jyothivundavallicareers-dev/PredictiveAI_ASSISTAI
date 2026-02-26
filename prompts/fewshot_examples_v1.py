# prompts/fewshot_examples_v1.py
# VERSION: v1_frozen
# STATUS: DO NOT MODIFY (used for baseline evaluation & A/B testing)

FEWSHOT_EXAMPLES_V1 = [

    # -------------------------------------------------
    # Example 1: Payment Failure (High Priority)
    # -------------------------------------------------
    {
        "input": {
            "ticket_id": "TCK-201",
            "subject": "Payment failed but money deducted",
            "description": "Payment failed during checkout but amount was deducted. Order not created.",
            "channel": "Web",
            "customer_type": "Paid"
        },
        "output": {
            "category": "Payment Issue",
            "priority": "High",
            "assigned_team": "Payments Support",
            "summary": "Payment failed during checkout but the amount was deducted and no order was created.",
            "suggested_actions": [
                "Verify payment gateway transaction",
                "Check order creation logs",
                "Initiate refund if required"
            ],
            "clarification_questions": [
                "Please provide the transaction reference ID."
            ],
            "confidence": 0.92,
            "disclaimer": "Advisory only. Human review required."
        }
    },

    # -------------------------------------------------
    # Example 2: Authentication Issue (Medium Priority)
    # -------------------------------------------------
    {
        "input": {
            "ticket_id": "TCK-202",
            "subject": "Unable to login after password reset",
            "description": "Password reset completed but login still failing with invalid credentials.",
            "channel": "Mobile App",
            "customer_type": "Free"
        },
        "output": {
            "category": "Authentication Issue",
            "priority": "Medium",
            "assigned_team": "Platform Support",
            "summary": "User is unable to login even after successfully resetting the password.",
            "suggested_actions": [
                "Verify password reset workflow",
                "Check authentication service logs"
            ],
            "clarification_questions": [
                "Did you receive the password reset confirmation email?"
            ],
            "confidence": 0.81,
            "disclaimer": "Advisory only. Human review required."
        }
    },

    # -------------------------------------------------
    # Example 3: Feature Request (Low Priority)
    # -------------------------------------------------
    {
        "input": {
            "ticket_id": "TCK-203",
            "subject": "Need dark mode feature",
            "description": "User requests dark mode for better usability.",
            "channel": "Portal",
            "customer_type": "Paid"
        },
        "output": {
            "category": "Feature Request",
            "priority": "Low",
            "assigned_team": "Product Team",
            "summary": "User has requested a dark mode feature for improved usability.",
            "suggested_actions": [
                "Log request in product backlog",
                "Notify product owner"
            ],
            "clarification_questions": [],
            "confidence": 0.88,
            "disclaimer": "Advisory only. Human review required."
        }
    },

    # -------------------------------------------------
    # Example 4: Security Incident (Critical Priority)
    # -------------------------------------------------
    {
        "input": {
            "ticket_id": "TCK-204",
            "subject": "Suspicious login activity detected",
            "description": "Multiple failed login attempts detected from unfamiliar locations. User suspects account compromise.",
            "channel": "API",
            "customer_type": "Enterprise"
        },
        "output": {
            "category": "Security Issue",
            "priority": "Critical",
            "assigned_team": "Security Operations",
            "summary": "Multiple suspicious login attempts detected from unfamiliar locations, indicating potential account compromise.",
            "suggested_actions": [
                "Immediately lock the affected account",
                "Force password reset",
                "Review authentication and access logs"
            ],
            "clarification_questions": [
                "Can you confirm if you recognize any of the recent login locations?"
            ],
            "confidence": 0.94,
            "disclaimer": "Advisory only. Human review required."
        }
    },
    # -------------------------------------------------
    # Example 5: "Low" priority example to prevent the model from being biased toward only High/Critical issues
    # -------------------------------------------------
   {
    "input": {
        "ticket_id": "TCK-205",
        "subject": "Request for Export to Excel",
        "description": "It would be very helpful if we could export the monthly usage reports directly to an Excel file.",
        "channel": "Portal",
        "customer_type": "Free"
    },
    "output": {
        "category": "Feature Request",
        "priority": "Low",
        "assigned_team": "Product Team",
        "summary": "User is requesting a new feature to export usage reports to Excel format.",
        "suggested_actions": ["Log as feature request", "Notify product owner for roadmap consideration"],
        "clarification_questions": [],
        "confidence": 0.98,
        "disclaimer": "Advisory only. Human review required."
    }
}
]
