from tools.github_tool import search_repos
from tools.weather_tool import get_weather

def execute_plan(plan):
    results = []

    for step in plan["steps"]:
        if step["tool"] == "github":
            output = search_repos(step["input"])
        elif step["tool"] == "weather":
            output = get_weather(step["input"])
        else:
            output = step["input"]

        results.append({
            "action": step["action"],
            "result": output
        })

    return results
