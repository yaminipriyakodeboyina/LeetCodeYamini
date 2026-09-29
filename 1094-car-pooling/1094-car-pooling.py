class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:



        '''
        iterate through the trips   O(n)

            fnd  and max to
        
        create [0]*[to+1] O(t)

        iterate over the each entry O(n)
            andd numPassengersiat from
            sub numPassengersi to

        prefix sum O(y)
        > capacity
            return False

        retun T

        O(t+n)

        O(t)
        '''

        # max_to = 0
        # for i in range(len(trips)):
        #     _, _, to = trips[i]

        #     max_to = max(to, max_to)

        # distance = [0]*(max_to+1)

        # for entry in trips:

        #     numPassengers, from_, to = entry

        #     distance[from_] += numPassengers
        #     distance[to] -= numPassengers

        # if distance[0] > capacity:
        #     return False

        # for i in range(1, len(distance)):
        #     distance[i] += distance[i-1]

        #     if distance[i] > capacity:
        #         return False
        # return True








        # '''

        # diff
        # 10, 0 , 5, -10
        # 10, 10, 15, 5

        # 10,0,2 5 2,3 

        # # '''
        # # max_to = 0
        # # for n,f,t, in trips:
        # #     max_to = max(max_to,t)

        # # diff = [0]* (max_to+1)

        # # for n,f,t in trips:
        # #     diff[f] += n
        # #     diff[t] -= n
        # # if diff[0] > capacity:
        # #     return False
        # # for i in range(1,len(diff)):
        # #     diff[i] += diff[i-1]
        # #     if diff[i] > capacity:
        # #         return False
        # # return True

        # # # max_t = 0
        # # # for n, f, t in trips:
        # # #     max_t = max(max_t, t+1)

        # # # diff = [0]* max_t

        # # # for n, f, t in trips:
        # # #     diff[f] += n

            
        # # #     diff[t] -= n
        # # # if diff[0] > capacity:
        # # #     return False
        # # # for i in range(1, max_t):
        # # #     diff[i] += diff[i-1]
        # # #     if diff[i] > capacity:
        # # #         return False
        # # # print(diff)
        # # # return True

        # # events = []
        # # for n, start, end in trips:
        # #     events.append([start, n])
        # #     events.append([end,-n])
            
        # # events.sort()
        # # current = 0
        # # for event, change in events:
        # #     current += change
        # #     if current > capacity:
        # #         return False
        # # return True


        # events = []

        # for num, start, end in trips:
        #     events.append((start,num))
        #     events.append((end, -num))
        # events.sort()

        # current = 0

        # for time, change in events:
        #     current += change
        #     if current > capacity:
        #         return False
        # return True


        events = []

        # intervals = trips

        for interval in trips:
            [num, from_, to_] = interval

            events.append((from_, num))
            events.append((to_, -num))

        events.sort()
        passengers = 0
        max_passengers = 0
        
        for event in events:

            passengers += event[1]

            max_passengers = max(passengers, max_passengers)
            if max_passengers > capacity:
                return False
        
        return True


        