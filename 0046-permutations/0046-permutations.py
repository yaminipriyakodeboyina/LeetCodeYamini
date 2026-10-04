class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:

        '''
        [1,2,3], [2,3,4]

        n, n-1, n-2....1
        bactracking:
            len(path) == n:
                append to the result

            iterate over the all nums:
                if num is visited:
                    continue
                append path
                add to visited
                bactrack()
                pop form tah and visited

        bactracking()

        time compelxity. n!*n
        sc O(n)

        '''


        def backtracking():

            if len(path) == n:
                result.append(path[:])
                return

            for i in range(n):

                if nums[i] in visited:
                    continue

                path.append(nums[i])
                visited.add(nums[i])
                backtracking()
                path.pop()
                visited.remove(nums[i])

            




        result = []
        path = []
        visited = set()
        n = len(nums)
        backtracking()
        return result



        # '''

        # def bacctracking():
        #     if len(path) == len(nums):
        #         result.append(list(path))
        #     for i in range(len(nums)):
        #         if nums[i] not in path:
        #             path.add(nums[i])
        #             bactracking()
        #             path.pop()
                    

        # return result
        # bacctracking()
        # path = {}

        # '''
        # def backtracking():
        #     if len(used) == len(nums): # 
        #         result.append(path[:])
        #         return

        #     for num in nums: # 
        #         if num not in used:
        #             path.append(num)
        #             used.add(num) 
        #             backtracking()
        #             path.pop()
        #             used.remove(num)

        # path = [] # [1,2,3], [2,1,3] [2,3,1][1,3,2]
        # used = set()
        # result = []
        # backtracking()
        # return list(result)
