import os
from state import PostState
from langchain_groq import ChatGroq
import requests

# 1. Groq LLM setup (Apni real key yahan dalna)

groq_api_key = os.getenv("GROQ_API_KEY")
llm = ChatGroq(
    temperature=0.7, 
    groq_api_key=GROQ_API_KEY, 
    model_name="llama-3.3-70b-versatile"
)

# 2. Researcher Node: Tavily API ke through data fetch karna
def researcher_node(state: PostState):
    print("--- RESEARCHING ---")
    query = f"Latest trends and insights about {state['topic']} for a professional LinkedIn post"
    
    # Tavily API Call
    url = "https://api.tavily.com/search"
    payload = {
        "api_key": os.getenv("TAVILY_API_KEY"), # Ya yahan bhi direct key daal sakte ho
        "query": query,
        "search_depth": "advanced"
    }
    
    try:
        response = requests.post(url, json=payload)
        results = response.json().get("results", [])
    except Exception as e:
        results = "Could not fetch data."
        
    return {"research_results": str(results)}

# 3. Drafting Node: AI se post likhwana
def drafting_node(state: PostState):
    print("--- DRAFTING ---")
    prompt = f"""
    You are an expert LinkedIn ghostwriter. 
    Write a high-engaging LinkedIn post about: {state['topic']}
    
    Use the following research data to make it insightful:
    {state['research_results']}
    
    Guidelines:
    - Start with a strong, curiosity-inducing hook.
    - Keep sentences short and punchy.
    - Use bullet points for readability.
    - End with a question to drive engagement.
    - Add 3-5 relevant hashtags at the end.
    """
    
    response = llm.invoke(prompt)
    return {"draft": response.content}