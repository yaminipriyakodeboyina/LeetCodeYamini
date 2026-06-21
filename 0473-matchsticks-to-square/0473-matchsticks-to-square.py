class Solution:
    def makesquare(self, matchsticks: List[int]) -> bool:
        '''
        000
        0 0 
        000
        add the matchsticks sqrt(total) integer
        return False

        sqrt() =. target sum
        4 subsets with sum = target sum and 
        return True

        1,1,1,2,3,4,4

        1,1,2
        1,3
        4
        4
        16

        4, 4

        4 subsets, target_sum, 0
        '''

        # def is_perfect_square(target, total_sum):
        #     if (target*target) == total_sum:
        #         return True
        #     return False

        n = len(matchsticks)

        total_sum = sum(matchsticks)

        if total_sum % 4 != 0:
            return False
        
        target_sum = total_sum // 4


        matchsticks.sort(reverse=True)
        mask = 0
        memo = {}
        def backtracking(index, count, cur_sum):
            nonlocal mask
            if count == 3:
                return True

            if cur_sum > target_sum:
                return False

            if mask in memo:
                return memo[mask]

            if cur_sum == target_sum:
                memo[mask] = backtracking(0, count+1, 0)
                return memo[mask]

            for j in range(index, n):

                if ((mask>>j) & 1) == 0:
                    mask |=  (1 << j)

                    if backtracking(j+1, count, cur_sum + matchsticks[j]):
                        return True

                    mask = mask ^ (1<<j)
            memo[mask] = False
            return memo[mask]

        return backtracking(0,0,0)

        


        
        


        