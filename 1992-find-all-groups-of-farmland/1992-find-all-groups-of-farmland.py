
class Solution:
    def findFarmland(self, land):
        m = len(land)
        n = len(land[0])

        ans = []

        for i in range(m):
            for j in range(n):

                if land[i][j] == 1:

                    r2 = i
                    c2 = j

                    # Find right boundary
                    while c2 + 1 < n and land[i][c2 + 1] == 1:
                        c2 += 1

                    # Find bottom boundary
                    while r2 + 1 < m and land[r2 + 1][j] == 1:
                        r2 += 1

                    ans.append([i, j, r2, c2])

                    # Mark the entire rectangle as visited
                    for x in range(i, r2 + 1):
                        for y in range(j, c2 + 1):
                            land[x][y] = 0

        return ans
