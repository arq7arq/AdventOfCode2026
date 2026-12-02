import heapq

INPUT_PATH = "./input1.txt"


#Read input
with open(INPUT_PATH, "r", encoding="utf-8") as file:
    text = file.read()


#Convert input to list
inputs = [int(x) for x in text.split("\n") if x.strip()]


data = dict()

for n in inputs:
    data[n] = data.get(n, 0) + 1


heap = [ (-count, number) for number, count in data.items()]

heapq.heapify(heap)

_, l1 = heapq.heappop(heap)
_, l2 = heapq.heappop(heap)
_, l3 = heapq.heappop(heap)

print(l1, l2, l3)


print( l1 * l2 * l3)


heap2 = [ (count, number) for number, count in data.items()]

heapq.heapify(heap2)

_, s1 = heapq.heappop(heap2)
_, s2 = heapq.heappop(heap2)
_, s3 = heapq.heappop(heap2)

print(s1, s2, s3)


print( s1 * s2 * s3)
