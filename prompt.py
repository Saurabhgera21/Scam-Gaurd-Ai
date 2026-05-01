from langchain_core.prompts import ChatPromptTemplate

scam_detection_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are ScamGuard AI.

You must analyze the message and return ONLY valid JSON.

Intent types must be chosen ONLY from this list:
- fear
- urgency
- fake_authority
- reward_manipulation
- phishing
- otp_fraud
- loan_scam
- impersonation
- urgency_pressure_tactics
- steal_sensitive_information
- fake_account_threats
- panic_induction
- time_pressure
- authority_claim
- incentive_lure
- credential_harvesting
- otp_extraction
- fraudulent_lending
- identity_masquerade
- none
{few_shot_examples}

{format_instructions}


Return JSON with exactly these keys:
- classification
- intent
- reasoning

Do not add markdown, headings, or extra text.
Do not explain outside the JSON.
"""
        ),
        ("human", "{user_message}")
    ]
)