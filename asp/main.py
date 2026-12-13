import os
from clingo.symbol import Number
from clingo.control import Control

def fetch_directories():
    game_dir = "../game/"
    results_path = "results.txt"
    clingo_script_path = "plaspformer.lp"

    SCRIPT_DIR = os.path.dirname(__file__)
    GAME_DIR = os.path.join(SCRIPT_DIR, game_dir)
    RESULTS_PATH = os.path.join(SCRIPT_DIR, results_path)
    CLINGO_SCRIPT_PATH = os.path.join(SCRIPT_DIR, clingo_script_path)

    return SCRIPT_DIR, GAME_DIR, RESULTS_PATH, CLINGO_SCRIPT_PATH

def fetch_script(file):
    with open(file, "r", encoding="utf-8") as f:
        return f.read()

def write_results(results):
    with open(RESULTS_PATH, "w", encoding="utf-8") as f:
        f.write(results)

class Context:
    """This is just for encoding stuff in Python and making it usable in clingo"""
    def below(self, y):
        return Number(y.number + 1)

def on_model(model):
    write_results(str(model))

if __name__ == '__main__':
    SCRIPT_DIR, GAME_DIR, RESULTS_PATH, CLINGO_SCRIPT_PATH = fetch_directories()
    
    ctl = Control()

    # Write the actual clingo script here (specific encodings are lowercase only)
    ctl.add("base", [], f"""{fetch_script(CLINGO_SCRIPT_PATH)}""")

    ctl.ground([("base", [])], context=Context())
    print(ctl.solve(on_model=on_model))
