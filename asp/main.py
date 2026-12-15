WIDTH = 15
HEIGHT = 7

from generate import generate_map

if __name__ == '__main__':
    for seed in range(1,4):
        generate_map(
            width=WIDTH, 
            height=HEIGHT,
            rand_freq=0.1,
            seed=seed,
            max_step=25,
            start=(2,5), 
            goal=(10,1)
        )
