class Solution:
    def minSetSize(self, arr: List[int]) -> int:
        counts = Counter(arr)
        print(counts)
        counts = sorted(counts.items(), key=lambda x:x[1], reverse= True)
        total_removed = 0
        set_size=0
        for num,count in (counts):
            total_removed += count
            set_size+=1
            
            if total_removed >= len(arr) //2:
                break
        return set_size
                
        
        