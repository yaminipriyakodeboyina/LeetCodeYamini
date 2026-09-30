class MyCalendar:

    def __init__(self):

        self.bookings = []

        

    def book(self, startTime: int, endTime: int) -> bool:
        # print(self.bookings)
        if not self.bookings:
            self.bookings.append([startTime, endTime])
            return True
        
        i = self.findIndex(startTime)

        if i-1 >=0 and self.bookings[i-1][1] > startTime:
                return False

        if i < len(self.bookings) and self.bookings[i][0] < endTime:
            return False

        self.bookings = self.bookings[:i] + [[startTime,endTime]] + self.bookings[i:]
        return True

            
    
    def findIndex(self,startTime):

        # left = 0
        # right = len(self.bookings)

        # while left < right:

        #     mid = (left+right)//2

        #     if self.bookings[mid][0] >= startTime:
        #         right = mid
        #     else:
        #         left  = mid+1
        # return left

        for i in range(len(self.bookings)):
            if startTime < self.bookings[i][0]:
                return i

        return len(self.bookings)


        

        


# Your MyCalendar object will be instantiated and called as such:
# obj = MyCalendar()
# param_1 = obj.book(startTime,endTime)