class Solution:
    def minMutation(self, startGene: str, endGene: str, bank: List[str]) -> int:
        
#       if end gene not in bank return -1
        
#       function to return.all 1 mutation neighbor genes
#       bfs
#       put the (start gene,step-0) in stack
#       seen
#       start gene in seen
#       while
#       pop the stack and get gene
#       see if it is target return the step
#       loop through nei and see it isn valid and not in seen
#       put it in stack and add in seen
#       return -1

        if endGene not in bank:
            return -1
        
        def getNeighbors(gene):
            neighbors = []
            for i in range(len(gene)):
                for c in "ACGT":
                    neighbors.append(gene[:i] + c + gene[i+1:])
            return neighbors
        
        q = deque([(startGene,0)])
        seen=set()
        
        while q:
            gene, step = q.popleft()
            
            if gene == endGene:
                return step
            
            neighbors = getNeighbors(gene)
            for nei in neighbors:
                if nei in bank and nei not in seen:
                    q.append((nei,step+1))
                    seen.add(nei)
        return -1
    
                
        
        
        