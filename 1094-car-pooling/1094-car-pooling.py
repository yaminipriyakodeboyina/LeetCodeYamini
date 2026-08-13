class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        '''

        diff
        10, 0 , 5, -10
        10, 10, 15, 5

        10,0,2 5 2,3 

        # '''
        # max_to = 0
        # for n,f,t, in trips:
        #     max_to = max(max_to,t)

        # diff = [0]* (max_to+1)

        # for n,f,t in trips:
        #     diff[f] += n
        #     diff[t] -= n
        # if diff[0] > capacity:
        #     return False
        # for i in range(1,len(diff)):
        #     diff[i] += diff[i-1]
        #     if diff[i] > capacity:
        #         return False
        # return True

        # # max_t = 0
        # # for n, f, t in trips:
        # #     max_t = max(max_t, t+1)

        # # diff = [0]* max_t

        # # for n, f, t in trips:
        # #     diff[f] += n

            
        # #     diff[t] -= n
        # # if diff[0] > capacity:
        # #     return False
        # # for i in range(1, max_t):
        # #     diff[i] += diff[i-1]
        # #     if diff[i] > capacity:
        # #         return False
        # # print(diff)
        # # return True

        # events = []
        # for n, start, end in trips:
        #     events.append([start, n])
        #     events.append([end,-n])
            
        # events.sort()
        # current = 0
        # for event, change in events:
        #     current += change
        #     if current > capacity:
        #         return False
        # return True


        events = []

        for num, start, end in trips:
            events.append((start,num))
            events.append((end, -num))
        events.sort()

        current = 0

        for time, change in events:
            current += change
            if current > capacity:
                return False
        return True