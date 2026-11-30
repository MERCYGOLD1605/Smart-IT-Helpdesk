import json

# ==========================================
# D1 - JSON Ticket Request
# ==========================================

print("\n========== D1 : JSON EXERCISE ==========\n")

ticket_json = '''
{
    "employee_id": 101,
    "department": "HR",
    "question": "My laptop is connected to Wi-Fi but internet is not working"
}
'''

ticket_data = json.loads(ticket_json)

print("Employee ID:", ticket_data["employee_id"])
print("Department:", ticket_data["department"])
print("Question:", ticket_data["question"])

response = {
    "employee_id": ticket_data["employee_id"],
    "detected_category": "Network",
    "suggested_action": "Reconnect Wi-Fi and restart network adapter."
}

print("\nResponse JSON:")

print(json.dumps(response, indent=4))


# ==========================================
# D2 - FAQ Retrieval Exercise
# ==========================================

print("\n========== D2 : FAQ RETRIEVAL ==========\n")

faq = {
    "password reset":
        "Use the company password reset portal. Never share your password with anyone.",

    "wifi internet":
        "Check whether Wi-Fi is enabled, reconnect to the approved network, and restart the network adapter. Contact IT if the issue continues.",

    "software access":
        "Raise an access request through the approved company service desk and include the business reason.",

    "laptop overheating":
        "Save your work, close unnecessary applications, keep ventilation areas clear and contact IT support if overheating continues.",

    "locked account":
        "Use the approved account unlock process or contact the IT service desk. Do not share passwords or one-time codes."
}

question = input("\nEnter your IT question: ").lower()

found = False

for keyword, answer in faq.items():

    if keyword in question:

        print("\nApproved Guidance:")
        print(answer)

        found = True
        break

if not found:

    print(
        "\nI could not find a verified answer. Please contact the IT service desk."
    )

print(
    "\nWhy retrieval is safer?"
)

print(
    "The system returns approved company guidance instead of inventing answers."
)


# ==========================================
# D3 - Rule-Based Agent Workflow
# ==========================================

print("\n========== D3 : RULE-BASED AGENT ==========\n")


def helpdesk_agent(user_question):

    q = user_question.lower()

    if any(word in q for word in ["wifi", "internet", "network"]):
        category = "Network"

    elif any(word in q for word in ["password", "account", "login"]):
        category = "Access"

    elif any(word in q for word in ["laptop", "hardware", "overheating"]):
        category = "Hardware"

    else:
        category = "Software"

    action = "Contact IT Service Desk"
    status = "Escalated"

    for keyword, answer in faq.items():

        if keyword in q:

            action = answer
            status = "Resolved via FAQ"

            break

    result = {
        "category": category,
        "action": action,
        "status": status
    }

    return result


question = input("\nAsk the agent a question: ")

result = helpdesk_agent(question)

print("\nAgent Response")

print(
    json.dumps(
        result,
        indent=4
    )
)

print(
"""
Explanation:

Rule-Based Parts:
1. Keyword classification
2. FAQ search
3. Fixed workflow
4. JSON response

To build a real Agentic AI system:
- Large Language Model
- Retrieval Database
- Vector Embeddings
- Tool Calling
- Memory
- Security Controls
- Human Approval Workflow
"""
)