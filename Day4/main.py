

INPUT_PATH = "input.txt"

with open(INPUT_PATH, "r", encoding="utf-8") as file :

    text = file.read()


tmps = text.split("\n")[:-1]

barcodes = []

for t in tmps:
    tmp = []
    for c in t:
        tmp.append(c)
    barcodes.append(tmp)


def compare_list(a,b):
    N = len(a)
    M = len(b)

    if N != M:
        return False

    for i in range(N):
        if a[i] != b[i]:
            return False
    return True

def need_repair(b):
    return True if "?" in b else False

def copy_list(a):
    res = []
    for i in a:
        res.append(i)
    return res


def change(b,k,vocab):
    
    
    N = len(b)
    part = N // k
    if N % k != 0:
        part += 1
    word = min(vocab) if vocab else "b"
    for i in range(0,k):
        ik = b[i:N:k]
        ik_set = set(ik)
        if len(ik_set) == 1 and "?" in ik_set:
            b[i:N:k] = [word] * len(b[i:N:k])
        elif len(ik_set) == 2 and "?" in ik_set:
            ik_set.remove("?")
            a = next(iter(ik_set))
            b[i:N:k] = [a] * len(b[i:N:k])
    if "?" in b :
        return None

    return b


def repair_barcode(b):
    N = len(b)
    vocab = set(b)
    vocab.remove("?")
    
    best = N + 1
    best_b = copy_list(b)

    for k in range(1,N):

        tmp = change(copy_list(b),k,vocab)

        if tmp != None:
            #print(f" k = {k} , x = {tmp}")
            test = count_instructions(tmp)
            if test < best:
                best = test
                best_b = tmp
    
    print(f"k = {best} , barcode = {b} , repaird = {best_b}")
    return best


def count_instructions(b):
    
    N = len(b)

    for k in range(1,N+1):
        pattern = b[:k]
        repeat = N // k
        remain = N % k
        valid = True
        for n in range(1,repeat):
            #print(pattern, k, repeat, remain, b[n*k:n*k+k])
            if not compare_list(pattern, b[n*k:n*k+k]):
                valid = False
               # print("pattern failed")

        if valid == True:
            #print(pattern[:remain], b[repeat*k:])
            if compare_list(pattern[:remain], b[repeat*k:]):
                #print(pattern)
                return k
        else:
            continue

    return N




counter = 0


for b in barcodes:
    
    if need_repair(b):
        counter += repair_barcode(b)
        
    else:
        counter += count_instructions(b)

print(counter)
