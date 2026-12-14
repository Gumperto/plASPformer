import os
from dotenv import load_dotenv

load_dotenv()

RAW_RESULTS = os.getenv("RAW_RESULTS")

def fetch_script(file):
    with open(file, "r", encoding="utf-8") as f:
        return f.read()

def write_results(results):
    if RAW_RESULTS is not None:
        with open(RAW_RESULTS, "w", encoding="utf-8") as f:
            f.write(results)
    else:
        raise Exception("No results file found! Check if you have generated the .env file with setup.sh!")

