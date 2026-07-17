class Solution:
    def minCost(self, n: int, cuts: List[int]) -> int:
        '''
        (0, n)
        length cuts
        
        0, k, n

        0,k and k,n

        left+1 = right
        return 0

        Bactracking

        eg

        1
        []. cost - 0

        0,1,2,3

        [1]

        0,1 1,2,3
        1       2 = 3


        0,1,2,3

        1,2

        0,1     1,2,3
        1       2
                1,2 2,3
                1      1

        cost = 1+2+1+1 = 5

        0,1,2,3

        0,1,2       2,3
        2           1
        1 1
        2+1+1+1 = 5


        0,1,2,3,4

        1,2

        0,1     1,2,3,4
        1       3
                1,2 2,3,4
                1      2

        cost = 1+3+1+2 = 7

        0,1,2,3,4

        0,1,2       2,3,4
        2           2
        1 1
        2+2+1+1 = 6


        (left, right)

        k
        def backtracking(left,right)
        base case completing all the cuts
        return 0

        for each cut in tyhe cuts:
            if not used
                visited to True
                bactracking(left,k)
                total = k-left +right-k
                backtracking to false

                min_val = 
        return min_val

        T(n) = T(k)+ T(n-k-1)
        3^n
        O(n)

        n^2*len(cuts)
        O(n^2)


        '''
        @cache
        def backtracking(left, right):

            if left+1 == right:
                return 0
            min_val = float("inf")
            for k in cuts:
                if left < k <right:
                    total = 0
                    total = backtracking(left, k)
                    total += k-left + right-k
                    total += backtracking(k, right)
                    min_val = min(min_val, total)
            return 0 if min_val == float("inf") else min_val

        return backtracking(0,n)

        '''
        0,1,2,3,4

        1,2

        backtracking(0,4)

 backtracking(0,1) 0             backtracking(0,2)           
 1+3                                2+2
  backtracking(1,4)             backtracking(2,4)  

     backtracking(1,2) 0            backtracking(0,1) backtracking(1,2) 1+1 =2    
     1+2 =3
       backtracking(2,4) 0          backtracking(2,4) 0
6
        
        visited     total
        1           0

        1
        []. cost - 0

        visited     total



        backtracking(0,1)




        '''
        