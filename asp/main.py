import os
from dotenv import load_dotenv
from clingo.control import Control

from context import Context, on_model
from files import fetch_script

if __name__ == '__main__':
    load_dotenv()

    ASP_DIR = os.getenv("ASP_DIR")
    if ASP_DIR is None:
        raise Exception("ASP_DIR not found! Check if you have run setup.sh!")
    CLINGO_SCRIPT_PATH = os.path.join(ASP_DIR, "plaspformer.lp")

    ctl = Control()

    # Write the actual clingo script here (specific encodings are lowercase only)
    ctl.add("base", [], f"""{fetch_script(CLINGO_SCRIPT_PATH)}""")

    ctl.ground([("base", [])], context=Context())
    print(ctl.solve(on_model=on_model))
