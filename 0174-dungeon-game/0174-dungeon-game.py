class Solution:
    def calculateMinimumHP(self, dungeon: List[List[int]]) -> int:

        '''

        0th row, 0th cols  has sum along rows and cols
        1,1 uneed select teh max from grid[i-1][j] and grid[i][j-1]+ grid[i][j]        
        at the end grid[i][j] is positive, initial health is 0
        or negetive return - grid[i][j]

        1 1
        1 1

        1 -2 (1-(-2), 1) 6-(-2)
        1 -5 (1-(-5)) = 6

        heal[present] + dun[cell] =  heal[]- dun[cell],1

        ''' 
        def get_health(i,j):
            if i >= m or j >=n:
                return float("inf")
            return result[i][j]


        m = len(dungeon)
        n = len(dungeon[0])
        result = [[0]*n for _ in range(m)]
        for i in range(m-1, -1, -1):
            for j in range(n-1, -1, -1):  

                if i == m-1 and j == n-1:
                    result[i][j] = max(1-dungeon[i][j],1)
                    continue
                right_health = get_health(i,j+1)
                down_health = get_health(i+1,j)
                result[i][j] = max(min(right_health, down_health)-dungeon[i][j],1)

        print(result)
        return result[0][0]

        