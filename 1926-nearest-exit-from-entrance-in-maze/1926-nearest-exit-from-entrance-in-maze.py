class Solution:
    def nearestExit(self, maze: List[List[str]], entrance: List[int]) -> int:


        

        '''
        start

        diretion

        add start in the queue
        mark start as "+"
        level = 1
        while queue
            for in range(len(queue))
                popleft the node

                node is a border

                row 0 or col 0 or row n-1 or col n-1

                    return level
                
                iterate on nei:
                    nei with in the matrix and is ".":
                        append to queue
                        mark it "."
                


            level += 1

        return -1

        '''











        
        # neighbours
        
        nei = [(-1,0),(1,0),(0,1),(0,-1)]
        
        # valid neighbours
        def vaid_nei(x,y):
            if x>=0 and x< len(maze) and y >=0 and y< len(maze[0])and maze[x][y] == ".":
                return True
            return False
        
        # valid exit cell
        def valid_exit(x,y):
            if x==0 or y==0 or x== len(maze)-1 or y == len(maze[0])-1:
                return True
            return False
            
        
        # set entrance as wall
        [ex,ey] = entrance
        maze[ex][ey] = "+"
        
        # define stack
        queue = deque([(ex,ey,1)])
        
        # create seen set (x, y, steps)
       
        # while stack
        # pop left stack
        
        # for each nei 
        
        # it is not seen and not wall
        # if exit
            # retrurn
        # add to seen
        # add to stasck
        while queue:
            x,y,steps = queue.popleft()
            
            for dx,dy in nei:
                next_row,next_col= x+dx,y+dy
                if vaid_nei(next_row,next_col) :
                    if valid_exit(next_row,next_col):
                        return steps
                    maze[next_row][next_col]='+'
                    queue.append((next_row,next_col,steps+1))
        return -1
                    
                    
        
        
        
        
        
        
        