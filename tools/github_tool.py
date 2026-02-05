import os
import requests

def search_repos(query):
    url = "https://api.github.com/search/repositories"
    headers = {
        "Authorization": f"token {os.getenv('GITHUB_TOKEN')}"
    }
    params = {"q": query, "per_page": 3}

    response = requests.get(url, headers=headers, params=params)
    response.raise_for_status()

    repos = response.json()["items"]

    return [
        {
            "name": repo["full_name"],
            "stars": repo["stargazers_count"],
            "url": repo["html_url"]
        }
        for repo in repos
    ]
