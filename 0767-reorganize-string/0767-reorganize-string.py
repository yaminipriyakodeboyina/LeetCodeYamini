import heapq
class Solution:
    def reorganizeString(self, s: str) -> str:
        '''
        c = Counter(s)
        heap = []
        priority = len(c) - 1
        for key in c:
            heapq.heappush(heap,(priority, c[key],key))
            priotity -= 1
        result = []
        while heap:
            item = heapq.heapop(heap)
            result.append(item[2])
            item[0] = priority - len(heap)
            item[1] -=1
            if item[1] > 0:
                heapq.heappush(heap, item)
        return "".join(result)
        '''

        heap = [[-count, char] for char, count in Counter(s).items()]
        heapify(heap)
        ans = []
        while heap:
            item = heappop(heap)
            if not ans or ans[-1] != item[1]:
                ans.append(item[1])
                item[0] += 1
                if item[0] < 0:
                    heappush(heap,item)
            else:
                if not heap: return ''
                second_item = heappop(heap)
                ans.append(second_item[1])
                second_item[0] += 1
                if second_item[0] < 0:
                    heappush(heap,second_item)
                heappush(heap, item)
        return "".join(ans)






        # c = Counter(s) # O(n) a-2, b-1
        # heap = []
        # priotity = len(c) - 1 # 1
        # for key in c: # a
        #     heapq.heappush(heap,[-c[key],-priotity,key])
        #     priotity -= 1
        # result = [] #
        # print(heap)
        # while heap:
        #     item = heapq.heappop(heap) #  b,
        #     if result and item[2] == result[-1]:
        #         return "" 
        #     result.append(item[2])
        #     item[1] = item[1] + len(heap) + 1 # (2, 0, b)
        #     item[0] +=1
        #     if item[0] < 0:
        #         heapq.heappush(heap, item)
        #     print(heap)
        # return "".join(result)

        