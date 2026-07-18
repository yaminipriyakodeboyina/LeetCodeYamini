class Solution:
    def predictTheWinner(self, nums: List[int]) -> bool:

        '''
        0,1,2....n-1
        n

        dp(0,n-1)
        max(nums[0]+dp(1,n-1),nums[n-1]+ dp(0,n-2))

        def dp(left, right, isplayer1)
        left > right 
            return [0,0]
        if isplayer1
            [player1, player2] = dp(1,n-1, False)

            player1 += max(nums[0]+ dp(1,n-1, False)[],nums[n-1]+ dp(0,n-2, False))
        else
            player2 += max(nums[0]+dp(1,n-1, True),nums[n-1]+ dp(0,n-2, True))
        return [player1,player2]

        player1, player2 = dp(0,n-1)
        return player1>=player2

        TC 2^n
        O(n)

        with memo
        TC O(n^2)
        SC O(n^2)


        '''
        @cache
        def dp(left, right, isPlayer1):
            
            if left > right:
                return [0,0]
            
            if isPlayer1:
                [player1_left, player2_left] = dp(left+1,right, False)
                player1_left +=nums[left]
                
                [player1_right, player2_right] = dp(left,right-1, False)
                player1_right += nums[right]

                if player1_left > player1_right:
                    return [player1_left, player2_left]
                else:
                    return [player1_right, player2_right]
            else:

                [player1_left, player2_left] = dp(left+1,right, True)
                player2_left +=nums[left]
                
                [player1_right, player2_right] = dp(left,right-1, True)
                player2_right += nums[right]

                if player2_left > player2_right:
                    return [player1_left, player2_left]
                else:
                    return [player1_right, player2_right]
        n= len(nums)
        [player1, player2] = dp(0,n-1, True)
        return player1 >= player2


        '''
        0,1,2
        5,4,3

        [8, 3]5+dp(1,2) - 
        dp(1,2) - [3p1,4p2]4+dp(2,2)
                            [3p1,p2] dp(2,1)

        [3p1,p2]3+dp(0,1)
                    




        '''

        