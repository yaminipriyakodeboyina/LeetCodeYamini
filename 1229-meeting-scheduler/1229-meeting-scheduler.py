class Solution:
    def minAvailableDuration(self, slots1: List[List[int]], slots2: List[List[int]], duration: int) -> List[int]:





        '''
        return earlist time slot


        '''
        slot1 = slots1
        slot2 = slots2
        slot1.sort()
        slot2.sort()

        n = len(slot1)

        m = len(slot2)

        i = 0
        j = 0

        while i < n and j < m:


            start, end = max(slot1[i][0], slot2[j][0]), min(slot1[i][1], slot2[j][1])

            if end - start >= duration:
                return [start, start+duration]

            if slot1[i][1] > slot2[j][1]:
                j+=1
            else:
                i+=1
        return []

















        # i,j = 0,0
        # if len(slots1) == 0 or len(slots2) == 0:
        #     return []
        # slots1.sort()
        # slots2.sort()

        # while i < len(slots1) and j < len(slots2):
        #     max_start = max(slots1[i][0],slots2[j][0])
        #     min_end = min(slots1[i][1],slots2[j][1])

            
        #     if min_end - max_start >= duration:
        #         return [max_start, max_start+duration]
        #     if slots1[i][1] < slots2[j][1]:
        #         i+=1
        #     else:
        #         j+=1
        # return []
        