import re

# Function to label emails based on simple keyword rules
def label_email(text: str) -> str:
    text = text.lower()
    if "log in" in text or "reset password" in text or "system access" in text:
        return "login_issue"
    elif "verification" in text:
        return "account_verification"
    elif "billing" in text or "pricing" in text or "charged twice" in text:
        return "billing_pricing"
    elif "integration" in text or "api" in text:
        return "integration_api"
    elif "servers down" in text or "downtime" in text or "system inaccessible" in text:
        return "downtime_system"
    elif "refund" in text:
        return "refund"
    else:
        return "general_query"
    
    # Simple text cleaner
def clean_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-z0-9\\s]", "", text)
    return text.strip()