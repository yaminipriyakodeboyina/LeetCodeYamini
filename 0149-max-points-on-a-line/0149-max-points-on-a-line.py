class Solution:
    def maxPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        if n == 1:
            return 1
        
        result = 2
        for i in range(len(points)):
            count = defaultdict(int)
            for j in range(len(points)):
                if i != j:
                    tan = math.atan2(points[j][1]-points[i][1],
                                    points[j][0]- points[i][0]) 
                    count[tan] +=1
            result = max(result, max(count.values())+1)
        return result

