class Solution:
    def calculateMinimumHP(self, dungeon: List[List[int]]) -> int:



        '''
        health = [][]
        ietrate form back
        health[i][j] = max(dungeon[i][j],1)
        health[1][j] = max(min(health(right, down)+dungeon[i][j]), 1)

        '''

        m = len(dungeon)
        n = len(dungeon[0])
        health = [[0] * n for _ in range(m)]


        def getMinHealth(i,j):
            right, down = float("inf"), float("inf")
            if 0 <= i+1 < m and 0 <= j < n:
                right = health[i+1][j]

            if 0 <= j+1 < n:
                down = health[i][j+1]
            min_health = min(right, down)

            return min_health if min_health != float("inf") else 1

        
        for i in range(m-1,-1,-1):
            for j in range(n-1,-1,-1):

                health[i][j] = max(getMinHealth(i,j) - dungeon[i][j],1)
        return health[0][0]











        m = len(dungeon)
        n = len(dungeon[0])

        health = [[0]*n for _ in range(m)]

        def getMinhealth(i,j):
            right, down = float("inf"), float("inf")
            if i+1 < m-1:
                down = health[i+1][j]
            
            if j+1 < n-1:
                right = health[i][j+1]
            minhealth = min(down, right)

            return minheath if minhealth != float("inf") else 1

        for i in range(m-1, -1, -1):
            for j in range(n-1, -1, -1):
                health[i][j] = max(getMinhealth(i,j)-dungeon[i][j], 1)

        return health[0][0]


        # '''

        # 0th row, 0th cols  has sum along rows and cols
        # 1,1 uneed select teh max from grid[i-1][j] and grid[i][j-1]+ grid[i][j]        
        # at the end grid[i][j] is positive, initial health is 0
        # or negetive return - grid[i][j]

        # 1 1
        # 1 1

        # 1 -2 (1-(-2), 1) 6-(-2)
        # 1 -5 (1-(-5)) = 6

        # heal[present] + dun[cell] =  heal[]- dun[cell],1

        # ''' 
        # def get_health(i,j):
        #     if i >= m or j >=n:
        #         return float("inf")
        #     return result[i][j]


        # m = len(dungeon)
        # n = len(dungeon[0])
        # result = [[0]*n for _ in range(m)]
        # for i in range(m-1, -1, -1):
        #     for j in range(n-1, -1, -1):  

        #         if i == m-1 and j == n-1:
        #             result[i][j] = max(1-dungeon[i][j],1)
        #             continue
        #         right_health = get_health(i,j+1)
        #         down_health = get_health(i+1,j)
        #         result[i][j] = max(min(right_health, down_health)-dungeon[i][j],1)

        # print(result)
        # return result[0][0]

        