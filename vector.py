from heapq import heappush, heappop

def astar(grid, start, goal):
    rows, cols = len(grid), len(grid[0])
    def valid(p):
        return 0 <= p[0] < rows and 0 <= p[1] < cols and grid[p[0]][p[1]] == 0
    if not valid(start) or not valid(goal):
        return None
    def h(p):
        return abs(p[0]-goal[0])+abs(p[1]-goal[1])
    queue = [(h(start), 0, start)]
    cost, parent = {start: 0}, {}
    while queue:
        _, g, p = heappop(queue)
        if g != cost[p]:
            continue
        if p == goal:
            path = [p]
            while p in parent:
                p = parent[p]
                path.append(p)
            return path[::-1]
        for dr, dc in [(1,0),(-1,0),(0,1),(0,-1)]:
            q = (p[0]+dr,p[1]+dc)
            if valid(q) and g+1 < cost.get(q,float("inf")):
                cost[q], parent[q] = g+1, p
                heappush(queue,(g+1+h(q),g+1,q))
    return None

if __name__ == "__main__":
    print(astar([[0,0,0],[1,1,0],[0,0,0]], (0,0), (2,2)))
