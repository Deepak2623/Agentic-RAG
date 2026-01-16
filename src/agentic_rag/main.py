import os
from dotenv import load_dotenv
load_dotenv() # MUST BE BEFORE GRAPH IMPORT

from agentic_rag.graph import app

def run():
    # This query will trigger the 'Web Search' logic because it contains '2026'
    inputs = {"question": "What happened in the year 2026?"}
    for output in app.stream(inputs):
        for key, value in output.items():
            print(f"Finished: {key}")
    
    # Final Answer
    # Depending on the run, value might be from 'generate' node
    if "generate" in output:
        print("\nANSWER:", output["generate"]["generation"])

if __name__ == "__main__":
    run()