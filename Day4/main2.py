import numpy as np


INPUT_PATH = "input.txt"


MAP = {
        "?": 0,
        "r": 1,
        "o": 2,
        "y": 3,
        "g": 4,
        "b": 5,
        "v": 6
}


with open(INPUT_PATH, "r", encoding="utf-8") as file:
    text = file.read()


barcode = []

tmp = text.split("\n")[:-1]

for i in tmp:
    for j in i:
        barcode.append(j)


barcode_num = [MAP[x] for x in barcode]

b_np = np.array(barcode_num, dtype=int)

N = len(b_np)


for k in range(1,N+1):

    print(k) 
    b_np_2 = b_np.copy()

    part = N // k 
    if N % k != 0:
 #       print(k-(N%k))
        tmp = np.zeros((1, k - (N % k)))
        b_np_2 = np.append(b_np_2, tmp)
        part += 1
    b_np_k = b_np_2.reshape(part,k)

    
    counts = [np.unique(b_np_k[:, i]).size for i in range(b_np_k.shape[1])]
    
    valid = True

    for i in counts:
        if i > 2:
            valid = False
            
    if valid:
        break

print(f"k = {k}")

