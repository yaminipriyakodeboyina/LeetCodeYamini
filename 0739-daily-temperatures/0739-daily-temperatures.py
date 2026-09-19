class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:


        '''
        75, 75 74

        75, 75, 74
        73 73, 74
        ans 
        O(n^2)

        stack

        iterate over the nums+1:
            num+1 = float
            while stack and stack[-1] > nums[i]:
                pop the index

                ans[index] = nums[i]
            stack.append(i)
        return ans
        '''
        nums = temperatures
        n = len(temperatures)
        stack = []
        ans = [0]*n

        for i in range(n):
            while stack and nums[stack[-1]] < nums[i]:
                index = stack.pop()
                ans[index] = i-index
            stack.append(i)
        return ans












        # '''
        # 73,78,72,71,70,79

        # stack
        # montonically decreasing stack
        # indexex stack

        # iterate over the elments:
        #     while stack and temperate < current:
        #         pop
        #         answer[pooped vcalue] = current-index
        #     append

        # '''


        # stack = []
        # n = len(temperatures)
        # ans = [0]*n
        # for i in range(len(temperatures)):
        #     while stack and temperatures[stack[-1]] < temperatures[i]:
        #         index = stack.pop()
        #         ans[index] = i - index
        #     stack.append(i)
        # return ans

        # # '''
        # # iterate through the array
        # # while stack and nums[stack[-1]] < nums[i]:
        # #     index = stack.pop()
        # #     result[index] = i - index
        # # return result
        # # '''

        # # stack = [] # [2,5] [73,74,75,71,69,72,76,73]
        # # result = [0]* len(temperatures) # [1,1,4,2,1,1,0,0]
        # # for i in range(len(temperatures)): # 4
        # #     while stack and temperatures[stack[-1]] < temperatures[i]:
        # #         index = stack.pop()
        # #         result[index] = i-index
        # #     stack.append(i)
        # # return result

       
       
       
       
       
       
       
       
       
       
       
       
       
       
        # '''
        # interrate through array
        # add to the decrease monotonic stack
        # if conditions is true
        # push index
        # if condition is false
        # pop and set the no of day diff
        # diff is the index
        # '''

        # # n = len(temperatures)
        # # result = [0] * n
        # # stack = []
        # # for curday, temp in enumerate(temperatures):
        # #     while stack and temperatures[stack[-1]] < temp:
        # #         prevday = stack.pop()
        # #         result[prevday]=curday - prevday
        # #     stack.append(curday)
        # # return result

        # '''
        # interrate in reverse order:
        #     if hotter set 0
        #         continue
        #     days =1
        #     while current day temp < next day:
        #         days = days+ next day value
        #     curr day value = days
        # '''
        # l = len(temperatures)
        # result = [0] * l
        # hotter = 0
        # for curday in range(l-1, -1, -1):
        #     if temperatures[curday] >= hotter:
        #         hotter = temperatures[curday]
        #         continue
            
        #     days=1
        #     while temperatures[curday] >= temperatures[curday + days]:
        #         days = days + result[curday + days]
        #     result[curday] = days
        # return result







        