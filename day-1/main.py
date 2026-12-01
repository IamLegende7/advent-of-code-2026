# %% [markdown]
#
# # Day 1
#
# This code is horrible as I sadly seem to have forgotten the `sorted()` syntax.
#
# It sure has been a while.. I (mainly) only wrote C++ in the last few Months.

# %%

from pathlib import Path
import os
os.chdir(Path(__file__).parent)

# %%

def load_data(path: Path) -> List[int]:
    output = []
    with open(path, "r") as file:
        for line in file.readlines():
            output.append(int(line.strip()))
    return output

# %%

def main() -> int:
    data = load_data(Path("input.txt"))
    values = {}
    for key in data:
        values[key] = values.get(key, 0) + 1
        print(f"Key values[{key}] is now {values[key]}")

    result = 1
    ids = [(0, 0), (0, 0), (0, 0)]
    for key in values.keys(): # Forgot sorted() syntax; whoops!
        value = values[key]
        print(f"  {key}: {value}")
        for i in range(3):
            if (value > ids[i][1]):
                ids.insert(i, (key, value))
                ids.pop()
                break

    print("Most common ids:")
    for i in range(3):
        print(f"   {ids[i][0]}: {ids[i][1]}")
        result *= ids[i][0]

    return result

# %%

if __name__ == "__main__":
    print(f"===> {main()} <===")
