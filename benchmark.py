"""Seeded path-planning benchmark: compare A* to a BFS reference."""
import argparse
import json
import platform
import random
import statistics
import time
from collections import deque
from vector import astar

def bfs(grid,start,goal):
    h,w=len(grid),len(grid[0])
    q=deque([start])
    parent={start:None}
    while q:
        p=q.popleft()
        if p==goal:
            path=[]
            while p is not None:
                path.append(p)
                p=parent[p]
            return path[::-1]
        for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)]:
            x,y=p[0]+dx,p[1]+dy
            if 0<=x<h and 0<=y<w and not grid[x][y] and (x,y) not in parent:
                parent[(x,y)]=p
                q.append((x,y))
    return None

def benchmark(size=60, cases=20, seed=42):
    if not 2<=size<=300 or not 1<=cases<=500:
        raise ValueError("size 2..300, cases 1..500")
    rng=random.Random(seed)
    durations={"astar":[],"bfs":[]}
    reachable=0
    for _ in range(cases):
        grid=[[int(rng.random()<.23) for _ in range(size)] for _ in range(size)]
        start,goal=(0,0),(size-1,size-1)
        grid[0][0]=grid[-1][-1]=0
        result={}
        for name,fn in [("astar",astar),("bfs",bfs)]:
            t=time.perf_counter_ns()
            path=fn(grid,start,goal)
            durations[name].append((time.perf_counter_ns()-t)/1e6)
            result[name]=None if path is None else len(path)-1
        if result["astar"]!=result["bfs"]:
            raise AssertionError("Path cost mismatch")
        reachable+=result["astar"] is not None
    return {"python":platform.python_version(),"platform":platform.platform(),"seed":seed,
        "size":size,"cases":cases,"reachable":reachable,"cost_agreement":cases,
        "median_ms":{k:statistics.median(v) for k,v in durations.items()}}

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--size",type=int,default=60)
    p.add_argument("--cases",type=int,default=20)
    p.add_argument("--seed",type=int,default=42)
    a=p.parse_args()
    print(json.dumps(benchmark(a.size,a.cases,a.seed),indent=2))
