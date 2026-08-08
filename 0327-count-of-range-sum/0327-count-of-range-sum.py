class Solution:
    def countRangeSum(self, nums: List[int], lower: int, upper: int) -> int:

        '''
        prefixsum + mergesort

        add 0 to prefix 
        cal the prefix for the nums array

        mergesort(0, len(prefix)-1)

            count = mergesort(left, mid)+ mergesort(mid+!,right)

            cal index of sum rangethe >= lower and > higher
            and diff of the to get the count

            merge and sort the left, mid and right
            return count

        '''

        prefix = [0]

        for number in nums:
            prefix.append(prefix[-1]+number)


        temp =[0]*len(prefix)

        def mergesort(left, right):

            if left >= right:
                return 0

            mid = (left+right)//2

            count = mergesort(left, mid) + mergesort(mid+1, right)

            lower_pointer = mid+1 # >= lower

            upper_pointer = mid+1 

            for first in range(left, mid+1):

                while lower_pointer <= right and prefix[lower_pointer] - prefix[first] < lower:
                    lower_pointer += 1

                while upper_pointer <= right and prefix[upper_pointer] - prefix[first] <= upper:
                    upper_pointer+=1

                count += upper_pointer - lower_pointer


            i = left
            j = mid+1
            k = left

            while i <= mid and j <= right:

                if prefix[i] <= prefix[j]:
                    temp[k] = prefix[i]
                    i+=1
                else:
                    temp[k] = prefix[j]
                    j+=1
                k+=1

            while i <= mid:
                temp[k] = prefix[i]
                i += 1
                k += 1

            while j <= right:
                temp[k] = prefix[j]
                j+=1
                k+=1

            prefix[left:right+1] = temp[left:right+1]


            return count


            


 






        
        return mergesort(0, len(prefix)-1)

