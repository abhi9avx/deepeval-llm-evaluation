import os
from dotenv import load_dotenv

def setup_environment():
    """Initializes environment variables and cleans up conflicts."""
    load_dotenv(".env.local", override=True)
    if "OPENAI_BASE_URL" in os.environ:
        print("DEBUG: Removing OPENAI_BASE_URL to ensure we hit OpenAI directly.")
        del os.environ["OPENAI_BASE_URL"]
    
    # Prevent DeepEval from automatically opening the browser
    os.environ["CONFIDENT_OPEN_BROWSER"] = "0"
