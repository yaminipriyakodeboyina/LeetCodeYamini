class Solution:
    def mostBooked(self, n: int, meetings: List[List[int]]) -> int:


        meetings.sort()

        available = list(range(n))
        heapq.heapify(available)

        busy = []  # (end_time, room)
        count = [0] * n

        for start, end in meetings:
            duration = end - start

            while busy and busy[0][0] <= start:
                _, room = heapq.heappop(busy)
                heapq.heappush(available, room)

            if available:
                room = heapq.heappop(available)
                heapq.heappush(busy, (end, room))
            else:
                prev_end, room = heapq.heappop(busy)
                heapq.heappush(busy, (prev_end + duration, room))

            count[room] += 1

        return count.index(max(count))