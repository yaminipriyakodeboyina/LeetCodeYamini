class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:




        def backtracking():

            if len(path) == n:
                result.append(path[:])
                return

            for i in range(n):
                
                

                if i in visited:
                    continue

                if i > 0 and (i-1) not in visited and nums[i-1] == nums[i]:
                    continue

                path.append(nums[i])
                visited.add(i)
                backtracking()
                path.pop()
                visited.remove(i)

            




        result = []
        path = []
        visited = set()
        n = len(nums)
        nums.sort()
        backtracking()
        return result



        # def backtracking():
        #     if len(path) == len(nums):
        #         result.append(path[:])
        #         return

        #     for num in counter:
                
        #         if counter[num]>0:
        #             path.append(num)
        #             counter[num]-=1
        #             backtracking()
        #             counter[num]+=1
        #             path.pop()
                    






        # result = []
        # path = []
        # counter = Counter(nums)
        # backtracking()
        # return result

        