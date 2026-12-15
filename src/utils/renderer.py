import re

from .files import write_results

CHARACTER_SET = {
    "start": '&',
    "goal": '@',
    "solid": 'O',
    "empty": ' '
}

def parse_atom(string):
    matches = re.findall(r'-?\d*\.?\d+', string)
    nums = [int(x) for x in matches] 
    assert len(nums) == 2, f"This should only be parsing 2 numbers for the set of coordinates.\
                             Currently parsing {len(nums)} from numbers {nums}"
    return nums[0], nums[1]

def render(symbols, width, height,verbose=False):
    """This function has direct access to the model and is 
    utilized to extract results before a solution is returned"""
    tiles = [['*' for _ in range(width)] for _ in range(height)]

    atoms = list(map(str, symbols(shown=True)))

    for atom in atoms: 
        for key in CHARACTER_SET:
            if atom.startswith(key):
                x, y = parse_atom(atom)
                if tiles[y][x] in [CHARACTER_SET["start"], CHARACTER_SET["goal"]]:
                    continue
                else:
                    tiles[y][x] = CHARACTER_SET[key]

    for row in tiles:
        print("".join(str(j) for j in row))

    if verbose == True:
        print(atoms)
