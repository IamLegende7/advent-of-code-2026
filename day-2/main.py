# %% [markdown]
#
# # Day 2
#
# I just now noticed I forgot to do Part 2 of yesterdays puzzle..
#
# Anyways, I looked up sorted()-syntax yesterday after having to resort to manually sorting entries - no way I'm ever forgetting that again!
# (My solution for today still looks horrible either way)

# %%

from pathlib import Path
import os
os.chdir(Path(__file__).parent)
print(Path.cwd())

# %%

chars = ["r", "o", "y", "g", "b", "v"]
char_count = len(chars)

def int_to_c(i: int) -> str:
    return chars[i]

def c_to_int(c: str) -> int:
    if (not c in chars):
        print(f"ERROR: char \"{c}\" not found in {chars}")
        return None
    return chars.index(c)

# %%

def load_program(path: Path, program_num: int) -> list[int]:
    result = []
    with open(path, "r") as file:
        contents = file.readlines()
        print(f"Read: {contents[min(program_num, len(contents)-1)].strip()}")
        for c in contents[min(program_num, len(contents)-1)].strip():
            integer = c_to_int(c)
            if not integer is None:
                result.append(integer)
    return result

# %% 

def get_distance(instruction: int, current_waypoint: int) -> int:
    if current_waypoint < instruction:
        target = instruction
    else:
        target = instruction + char_count
    return abs(target - current_waypoint)

# %% [markdown]
#
# ## Part 1

# %%

def part1() -> int:
    program = load_program(Path("part1/input.txt"), 0)

    current_waypoint = 0
    distance = 0
    for instruction in program:
        print(f"Instruction \"{int_to_c(instruction)}\":")
        print(f"  Current waypoint is {current_waypoint}")

        current_distance = get_distance(instruction, current_waypoint)
        current_waypoint = instruction

        print(f"  --> Distance: {current_distance}")
        distance += current_distance

    return distance

# %% 

if __name__ == "__main__":
    print(f"===> {part1()} <===")

# %% [markdown]
#
# ## Part 2

# %%

def print_program(program) -> None:
    print(program)
    for instruction in program:
        print(int_to_c(instruction), end="")
    print()

def part2() -> int:
    program = load_program(Path("part2/input.txt"), 0)
    print_program(program)

    integers = []
    optimal_chars = []
    for c in chars: integers.append(c_to_int(c))
    for slot in range(len(chars)):
        for i in integers:
            if i == 0:
                optimal_chars.append(i)
                integers.remove(i)
                break
            else:
                distances = []
                for x in integers: distances.append(get_distance(x, optimal_chars[-1]))
                if max(distances) == get_distance(i, optimal_chars[-1]):
                    optimal_chars.append(i)
                    integers.remove(i)
                    break
    print(optimal_chars)

    new_program = sorted(program, key=lambda c: optimal_chars.index(c))
    print_program(new_program)
    

    # Same as part1
    current_waypoint = 0
    distance = 0
    for instruction in new_program:
        current_distance = get_distance(instruction, current_waypoint)
        current_waypoint = instruction
        distance += current_distance

    return distance

# %% 

if __name__ == "__main__":
    print(f"===> {part2()} <===")
