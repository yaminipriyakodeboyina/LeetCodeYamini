class Solution:
    def change(self, amount: int, coins: List[int]) -> int:

        @cache
        def bactracking(i, cur_sum):
            if cur_sum == amount:
                return 1
            
            if cur_sum > amount or i == len(coins):
                return 0
            count = 0

            # for j in range(i, len(coin)):
            #     count += bactracking(j, cur_sum+coins[i])
            #     count += bactracking(j, cur_sum)

            count+=bactracking(i, cur_sum+coins[i])
            count+=bactracking(i+1, cur_sum)
            return count

        return bactracking(0,0)
            
        