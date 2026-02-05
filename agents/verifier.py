import json
from llm.llm_client import call_llm

SYSTEM_PROMPT = """
You are a Verifier Agent.
Check if output is complete and readable.
Fix missing or unclear parts.
Return valid JSON only.
"""

def verify_output(results):
    response = call_llm(SYSTEM_PROMPT, json.dumps(results))
    return json.loads(response)
