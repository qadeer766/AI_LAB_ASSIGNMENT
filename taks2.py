import random 
import time 
from collections import deque 
import pandas as pd 
import matplotlib.pyplot as plt 
import numpy as np

def bfs(arr, target):
    queue = deque(arr)
    while queue:
        val = queue.popleft()
        if val == target:
            return True
    return False

def dfs(arr, target): # Added missing colon
    for val in arr:
        if val == target:
            return True
    return False

Sizes = [1000, 40000, 80000, 200000, 1000000]
bfs_times = []
dfs_times = []

for size in Sizes:
    arr = random.sample(range(size * 2), size)
    target = arr[len(arr) - 220]
    
    # bfs times
    start = time.time() # Used lowercase 'start'
    bfs(arr, target)
    bfs_times.append(time.time() - start)
    
    # dfs times
    start = time.time() # Used lowercase 'start'
    dfs(arr, target)
    dfs_times.append(time.time() - start)

# Create DataFrame
df = pd.DataFrame({
    "Tree Size": Sizes,
    "BFS Time": bfs_times,
    "DFS Time": dfs_times
})

print(df)

x = np.arange(len(Sizes))

plt.bar(x, bfs_times)
plt.xticks(x, Sizes)
plt.title("BFS Time Complexity")
plt.xlabel("Tree Size")
plt.ylabel("Time (seconds)")
plt.show()

plt.bar(x, dfs_times)
plt.xticks(x, Sizes)
plt.title("DFS Time Complexity")
plt.xlabel("Tree Size")
plt.ylabel("Time (seconds)")
plt.show()
