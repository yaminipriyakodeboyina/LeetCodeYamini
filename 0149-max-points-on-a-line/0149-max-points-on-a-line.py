class Solution:
    def maxPoints(self, points: List[List[int]]) -> int:

        '''
        same string line
        equal slope
        
        result = 0
        slope y1-y2/x2-x1
        iterate over the points
            iterate over the pooints and 
                have map of slope and no of points 
                and track max while add to the hasmap
            
            result = max(result,max+1)
        return result

        TC O(n^2)   and space complexityO(n)

        gcd


        def gcd(a,b)
         while b != 0
            a,b = b,a%b
        return a
        '''


        
        def gcd(a,b):
            while b != 0:
                a,b = b, a%b
            return a
        n = len(points)
        result = 1
        for i in range(n):
            slope = defaultdict(int)
            for j in range(n):
                if i == j:
                    continue
                dy = points[j][1]-points[i][1]
                dx = points[j][0]-points[i][0]
                g = gcd(abs(dy), abs(dx))
                dy = dy//g
                dx  = dx//g
                slope[(dy,dx)] += 1
                result = max(result, slope[(dy,dx)]+1)
        return result
























        # n = len(points)
        # if n == 1:
        #     return 1
        
        # result = 2
        # for i in range(len(points)):
        #     count = defaultdict(int)
        #     for j in range(len(points)):
        #         if i != j:
        #             tan = math.atan2(points[j][1]-points[i][1],
        #                             points[j][0]- points[i][0]) 
        #             count[tan] +=1
        #     result = max(result, max(count.values())+1)
        # return result

