

# roygbv

def sort_path(inputs):
    
    pattern = ["r", "o", "y", "g", "b", "v"]

    current = "r"

    count = {
        "r": inputs.count("r"),
        "o": inputs.count("o"),
        "y": inputs.count("y"),
        "g": inputs.count("g"),
        "b": inputs.count("b"),
        "v": inputs.count("v")
    }

    print(count)
    
    sorted_path = ""
    
    sp = pattern.copy()

    step = 0

    while step < 5:
        
        while sp[-1] != current:
            sp = sp[1:] + sp[:1]
        goal = None

        for i in range(5,-1,-1):
            if count[sp[i]] > 0:
                goal = sp[i]
                break
        
        sorted_path += goal * count[goal]
        current = goal
        count[goal] = 0
        step += 1
    return sorted_path
        

def calculate_path(current,goal):

    pattern = ["r","o","y","g","b","v"]
    pattern_size = 6

    start = pattern.index(current)
    end = pattern.index(goal)

    path = (end - start) % pattern_size
    
    if path == 0:
        path = 6

    return path


INPUT_PATH = "input.txt"

with open (INPUT_PATH, "r", encoding="utf-8") as file :
    text = file.read()

inputs = []

for i in text:
    if i == "\n":
        continue
    inputs.append(i)


current = "r"

total_path = 0

for i in inputs:
    goal = i
    path = calculate_path(current,goal)
    total_path += path
    current = goal


print(total_path)


sorted_path = sort_path(inputs)

print(sorted_path)

total_path = 0
current = "r"
for i in sorted_path:
    goal = i
    path = calculate_path(current, goal)
    total_path += path
    current = goal

print(total_path)
