
def maximumSafenessFactor(self, grid):
    """
      :type grid: List[List[int]]
      :rtype: int
    """
    if grid[0][0]==1 or grid[-1][-1]==1: return 0

    from collections import deque
    n = len(grid)
    inf = float('inf')
    dist = [[inf]*n for i in range(n)]
    path = deque([])
    for i in range(n):
        for j in range(n):
            if grid[i][j]==1:
                path.append((i,j))
                dist[i][j] = 0

    while path:
        i,j = path.popleft()
        for r,c in [(i+1,j),(i-1,j),(i,j+1),(i,j-1)]:
            if 0<=r<n and 0<=c<n and dist[r][c]==inf:
                dist[r][c] = 1 + dist[i][j]
                path.append((r,c))

    sfactor = [[-inf]*n for _ in range(n)]
    sfactor[0][0] = dist[0][0]
    path = deque([(0,0)])
    
    while path:
        i,j= path.popleft()
        for r,c in [(i+1,j),(i-1,j),(i,j+1),(i,j-1)]:
            if 0<=r<n and 0<=c<n and sfactor[r][c]<min(dist[r][c],sfactor[i][j]):
                sfactor[r][c] = min(dist[r][c],sfactor[i][j])
                path.append((r,c))
    
    return sfactor[n-1][n-1]


