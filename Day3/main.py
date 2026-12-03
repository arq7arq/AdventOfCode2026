
INPUT_PATH = "input.txt"


with open(INPUT_PATH, "r", encoding="utf-8") as file:
    text = file.read()


rows = text.split("\n")[:-1]

N = len(rows)
M = len(rows[0])

grid = []

for r in rows:
    tmp = []
    for j in r:
        tmp.append(j)
    grid.append(tmp)


if N != M :
    print("fail")
    exit()

counter = 0
# simple square

for k in range(1,N+1):
    for i in range(N-k+1):
        if i + k >= N:
            continue
        for j in range(M-k+1):
            if j + k >= M:
                continue

            a = grid[i][j]
            b = grid[i+k][j]
            c = grid[i][j+k]
            d = grid[i+k][j+k]

            if a == b == c == d == "#":
                counter += 1

print(counter)

print(text)

counter = 0
# with rotation 


def check_distance(i,j,k,p):
    xa, ya = (i, j)
    xb, yb = (i+k-p, j+p)
    xc, yc = (i+p, j-k+p)
    xd, yd = (i+k, j-k+2*p)

    ab = (xa - xb)**2 + (ya - yb)**2
    bd = (xb - xd)**2 + (yb - yd)**2
    cd = (xc - xd)**2 + (yc - yd)**2
    ac = (xa - xc)**2 + (ya - yc)**2

    if ab == bd == cd == ac:
        return True
    return False


def check_valid(i,j,k,p):

    if (0 <= i+k-p < N) and (0 <= i + p < N) and (0 <= i+k < N) and (0 <= j+p < M) and (0 <= j-k+p < M) and (0 <= j-k+2*p < M):
        return True
    else:
        return False


for i in range(N):
    for j in range(M):

        for k in range(1,N+1):
            for p in range(k):
                
                if check_valid(i,j,k,p):
 #                   print(i,j,k,p)

                    a = grid[i][j]
                    b = grid[i+k-p][j+p]
                    c = grid[i+p][j-k+p]
                    d = grid[i+k][j-k+2*p]
                    
                    if a == b == c == d == "#":
                        print(i,j,k,p)                        
                        print(f"a = {(i,j)} , b = {(i+k-p,j+p)}, c = {(i+p, j-k+p)} , d = {(i+k, j-k+2*p)}")
                        if check_distance(i,j,k,p):
                            counter += 1

print(counter)
