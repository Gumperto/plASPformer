import os
from dotenv import load_dotenv
from clingo.control import Control
from clingo.symbol import Function, Number

from asp.context import Context
from utils.renderer import render
from utils.files import fetch_script

def generate_map(width, height, seed=42, rand_freq=0.2, max_step=50, start=None, goal=None):
    load_dotenv()

    SRC_DIR = os.getenv("SRC_DIR")
    if SRC_DIR is None:
        raise Exception("SRC_DIR not found! Check if you have run setup.sh!")
    CLINGO_SCRIPT_PATH = os.path.join(SRC_DIR, "plaspformer.lp")

    ctl = Control(
        arguments=[
            f"--models=1", 
            f"--rand-freq={rand_freq}", 
            f"--seed={seed}"
        ]
    )

    context = Context(
        width=width, 
        height=height, 
        start=start, 
        goal=goal
    )

    ctl.load(CLINGO_SCRIPT_PATH)

    # Ground the base to keep start and goal fixed
    ctl.ground([("base", [])], context=context)

    # Do max_steps increments of t, finding solutions for each
    print(f"Generating for seed: {seed}")
    for t in range(1,max_step):
        ctl.ground(
            [("step",[Number(t)]), ("check", [Number(t)])], 
            context=context
        )

        query = Function("query", [Number(t)])

        ctl.assign_external(query, True)
        
        with ctl.solve(yield_=True) as handle:
            for i, model in enumerate(handle):
                print(f"Solution {i + 1} of t={t}")
                render(model.symbols,width=width,height=height,verbose=False)

        ctl.release_external(query)
