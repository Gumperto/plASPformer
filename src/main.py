from generate import generate_map
from utils.cmdline import parse_arg

if __name__ == '__main__':
    # Namespace(width=10, height=10, start=None, goal=None, rand_freq=0.1, seed=42, loop=False, max_step=50)
    args = parse_arg()

    # Generation parameters
    width = args.width
    height = args.height
    start = args.start
    goal = args.goal
    rand_freq = args.rand_freq
    seed = args.seed
    loop = args.loop
    max_step = args.max_step

    # Start - End for seed sequence
    start_seed = 1
    end_seed = 5

    if start is not None:
        start = tuple(map(int, start))

    if goal is not None:
        goal = tuple(map(int, goal))

    if loop == True:
        for seed in range(start_seed, end_seed + 1):
            generate_map(
                width=width, 
                height=height,
                rand_freq=rand_freq,
                seed=seed,
                max_step=max_step,
                start=start, 
                goal=goal
            )
    else:
        generate_map(
            width=width, 
            height=height,
            rand_freq=rand_freq,
            seed=seed,
            max_step=max_step,
            start=start, 
            goal=goal
        )
