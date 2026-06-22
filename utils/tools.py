import requests
import os

def search_tool(query):
    url = "https://app.tavily.com/home"
    payload = {
        "api_key": os.getenv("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"),
        "query": query,
        "search_depth": "advanced"
    }
    response = requests.post(url, json=payload)
    return response.json().get("results", [])