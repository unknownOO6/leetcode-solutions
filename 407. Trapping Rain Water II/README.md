# 407. Trapping Rain Water II

### Difficulty: Hard

## Description
Given an m x n integer matrix heightMap representing the height of each unit cell in a 2D elevation map, return the volume of water it can trap after raining.

 
Example 1:


Input: heightMap = [[1,4,3,1,3,2],[3,2,1,3,2,4],[2,3,3,2,3,1]]
Output: 4
Explanation: After the rain, water is trapped between the blocks.
We have two small ponds 1 and 3 units trapped.
The total volume of water trapped is 4.


Example 2:


Input: heightMap = [[3,3,3,3,3],[3,2,2,2,3],[3,2,1,2,3],[3,2,2,2,3],[3,3,3,3,3]]
Output: 10


 
Constraints:


	m == heightMap.length
	n == heightMap[i].length
	1 <= m, n <= 200
	0 <= heightMap[i][j] <= 2 * 104

## Submission Details
- **Status**: Accepted
- **Runtime**: 103
- **Memory**: 21460000
- **Language**: python3

## Code
```python3
from typing import List
import heapq

class Solution:
    def trapRainWater(self, heightMap: List[List[int]]) -> int:
        if not heightMap or not heightMap[0]:
            return 0

        m, n = len(heightMap), len(heightMap[0])

        visited = [[False] * n for _ in range(m)]
        heap = []

        # Add boundary cells
        for r in range(m):
            heapq.heappush(heap, (heightMap[r][0], r, 0))
            heapq.heappush(heap, (heightMap[r][n - 1], r, n - 1))
            visited[r][0] = True
            visited[r][n - 1] = True

        for c in range(1, n - 1):
            heapq.heappush(heap, (heightMap[0][c], 0, c))
            heapq.heappush(heap, (heightMap[m - 1][c], m - 1, c))
            visited[0][c] = True
            visited[m - 1][c] = True

        water = 0
        directions = [(1,0), (-1,0), (0,1), (0,-1)]

        while heap:
            height, r, c = heapq.heappop(heap)

            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                if (
                    0 <= nr < m and
                    0 <= nc < n and
                    not visited[nr][nc]
                ):
                    visited[nr][nc] = True

                    water += max(0, height - heightMap[nr][nc])

                    heapq.heappush(
                        heap,
                        (max(height, heightMap[nr][nc]), nr, nc)
                    )

        return water
```
