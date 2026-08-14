class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        '''

        

        '''
        # row = len(heights)
        # col = len(heights[0])
        # difference_matrix = [[math.inf]*col for _ in range(row)]
        # difference_matrix[0][0] = 0
        # visited = [[False]*col for _ in range(row)]
        # queue = [(0, 0, 0)]  # difference, x, y
        # while queue:
        #     difference, x, y = heapq.heappop(queue)
        #     visited[x][y] = True
        #     for dx, dy in [[0, 1], [1, 0], [0, -1], [-1, 0]]:
        #         adjacent_x = x + dx
        #         adjacent_y = y + dy
        #         if 0 <= adjacent_x < row and 0 <= adjacent_y < col and not visited[
        #                 adjacent_x][adjacent_y]:
        #             current_difference = abs(
        #                 heights[adjacent_x][adjacent_y]-heights[x][y])
        #             max_difference = max(
        #                 current_difference, difference_matrix[x][y])
        #             if difference_matrix[adjacent_x][adjacent_y] > max_difference:
        #                 difference_matrix[adjacent_x][adjacent_y] = max_difference
        #                 heapq.heappush(
        #                     queue, (max_difference, adjacent_x, adjacent_y))
        # return difference_matrix[-1][-1]

        rows = len(heights)
        cols = len(heights[0])

        min_effort = [
            [float("inf")] * cols
            for _ in range(rows)
        ]
        min_effort[0][0] = 0

        # effort, row, column
        heap = [(0, 0, 0)]

        directions = [
            (0, 1),
            (1, 0),
            (0, -1),
            (-1, 0),
        ]

        while heap:
            effort, row, col = heapq.heappop(heap)

            # Ignore an outdated heap entry.
            if effort > min_effort[row][col]:
                continue

            # This cell's minimum effort is finalized.
            if row == rows - 1 and col == cols - 1:
                return effort

            for row_change, col_change in directions:
                next_row = row + row_change
                next_col = col + col_change

                if not (
                    0 <= next_row < rows
                    and 0 <= next_col < cols
                ):
                    continue

                edge_effort = abs(
                    heights[next_row][next_col] - heights[row][col]
                )

                # Minimax relaxation:
                # effort of a path is its maximum edge effort.
                new_effort = max(effort, edge_effort)

                if new_effort < min_effort[next_row][next_col]:
                    min_effort[next_row][next_col] = new_effort
                    heapq.heappush(
                        heap,
                        (new_effort, next_row, next_col),
                    )

        return -1