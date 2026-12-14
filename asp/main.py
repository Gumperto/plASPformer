import os
from dotenv import load_dotenv
from clingo.control import Control
from clingo.symbol import Function, Number

from context import Context
from renderer import render
from files import fetch_script

WIDTH = 15
HEIGHT = 6

if __name__ == '__main__':
    load_dotenv()

    ASP_DIR = os.getenv("ASP_DIR")
    if ASP_DIR is None:
        raise Exception("ASP_DIR not found! Check if you have run setup.sh!")
    CLINGO_SCRIPT_PATH = os.path.join(ASP_DIR, "plaspformer.lp")

    ctl = Control()
    context = Context(width=WIDTH, height=HEIGHT, start=(2,3), goal=(12,4))

    # Write the actual clingo script here (specific encodings are lowercase only)
    ctl.load(CLINGO_SCRIPT_PATH)
    ctl.ground([("base", [])], context=context)

    for t in range(1,50):
        ctl.ground(
            [("step",[Number(t)]), ("check", [Number(t)])], 
            context=context
        )

        query = Function("query", [Number(t)])

        ctl.assign_external(query, True)
        
        with ctl.solve(yield_=True) as handle:
            for i, model in enumerate(handle):
                print(f"Solution {i + 1}")
                render(model.symbols,width=WIDTH,height=HEIGHT,verbose=False)

        ctl.release_external(query)
