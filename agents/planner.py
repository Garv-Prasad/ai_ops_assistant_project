import json
from llm.llm_client import call_llm

SYSTEM_PROMPT = """
You are a Planner Agent.
Convert user tasks into a JSON plan.
Output ONLY valid JSON.

Schema:
{
  "steps": [
    {
      "action": "string",
      "tool": "github | weather | none",
      "input": "string"
    }
  ]
}
"""

import re

def plan_task(user_task):
    response = call_llm(SYSTEM_PROMPT, user_task)
    json_text = re.search(r"\{.*\}", response, re.S).group()
    return json.loads(json_text)
