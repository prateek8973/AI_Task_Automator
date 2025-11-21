from langchain_google_genai import ChatGoogleGenerativeAI
from duckduckgo_search import DDGS
from dotenv import load_dotenv
import os

load_dotenv()
GEMINI_API_KEY = os.getenv("GOOGLE_API_KEY")

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",  # Updated model name
    api_key=GEMINI_API_KEY
)

# Web search
def search_web(query: str):
    try:
        results = DDGS().text(query, max_results=3)  # Get multiple results
        if not results:
            return "No results found."
        # Return top result or combine multiple
        return results[0]["body"]
    except Exception as e:
        return f"Search error: {str(e)}"

# Intent classifier
def classify_intent(user_input: str):
    try:
        prompt = f"""Classify this user input into ONE word only: search, summarize, or note.
        
Examples:
- "find information about Python" -> search
- "summarize this text" -> summarize
- "make notes from this" -> note

User Input: {user_input}

Reply with only ONE word: search, summarize, or note"""
        
        res = llm.invoke(prompt)
        intent = res.content.strip().lower()
        
        # Validate response
        if intent not in ["search", "summarize", "note"]:
            # Default to search if unclear
            return "search"
        return intent
    except Exception as e:
        print(f"Classification error: {e}")
        return "search"  # Default fallback

# Search agent
def search_agent(query: str):
    result = search_web(query)
    return f"🔍 Search Result:\n{result}"

# Summarizer agent
def summarizer_agent(text: str):
    try:
        res = llm.invoke(f"Summarize the following text clearly and concisely:\n\n{text}")
        return f"📝 Summary:\n{res.content}"
    except Exception as e:
        return f"Summarization error: {str(e)}"

# Notes agent
def note_agent(text: str):
    try:
        res = llm.invoke(f"Convert the following into clear bullet-point notes:\n\n{text}")
        return f"📋 Notes:\n{res.content}"
    except Exception as e:
        return f"Note creation error: {str(e)}"