# Woops!

It seems I forgot not only the syntax of python's `sorted()` function but also to do Part 2!

Code for both parts is really easy to do with that information:

```python
data = []
with open("input.txt", "r") as file:
    for line in file.readlines():
        data.append(int(line.strip()))

sorted_data = sorted(data, key=lambda x: data.count(x))

final_data = []
for x in sorted_data:
    if not x in final_data:
        final_data.append(x)

largest = final_data[-1]*final_data[-2]*final_data[-3]
# 228101132

smallest = final_data[0]*final_data[1]*final_data[2]
# 82294380
```