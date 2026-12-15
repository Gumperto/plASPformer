import argparse

def parse_arg():
    parser = argparse.ArgumentParser(
                        prog="plASPformer",
                        description="Generates 2D levels in ASP")

    parser.add_argument("-W", "--width", type=int, action="store", default=10, help="Generated map's weight. Default is 10.")
    parser.add_argument("-H", "--height", type=int, action="store", default=10, help="Generated map's height. Default is 10.")
    parser.add_argument("-s", "--start", nargs=2, action="store", default=None, help="Start position. Default is (1, height - 1 - 2), although note that this is only handled in a Context object. Takes 2 arguments.")
    parser.add_argument("-g", "--goal", nargs=2, action="store", default=None, help="Goal position. Default is (width - 1 - 2, height - 1 - 2), although note that this is only handled in a Context object. Takes 2 arguments.")

    parser.add_argument("-r", "--rand-freq", type=float, default=0.1, action="store", help="Probability that ASP engine makes a random choice")
    parser.add_argument("-S", "--seed", type=int, action="store", default=42, help="Seed to make random choices with. Default is 42.")
    parser.add_argument("-l", "--loop", type=bool, action="store", default=False, help="Whether to loop over a fixed sequence of seeds (if True) for variety or just test a single solution (if False). Default is False.")
    parser.add_argument("-m", "--max-step", type=int, action="store", default=50, help="Maximum number of timesteps t before the program stops building the solution. Default is 50.")

    args = parser.parse_args()
    return args
