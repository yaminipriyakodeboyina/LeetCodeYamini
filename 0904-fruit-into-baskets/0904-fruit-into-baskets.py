class Solution:
    def totalFruit(self, fruits: List[int]) -> int:


        '''
        2 baskets
        basket - one fruit

        2,1,3,1,1,2,1

        2, 

        ietarte over the numns:
            add too the dict with index

            while dict length > 2;
                left +=1
                remove the fruit
            
            cal length
        

        '''

        n = len(fruits)
        
        basket = defaultdict(int)
        left = 0
        result = 0
        for i in range(n):
            basket[fruits[i]] += 1

            while len(basket) > 2:
                basket[fruits[left]] -= 1
                if basket[fruits[left]] == 0:
                    del basket[fruits[left]]
                left += 1
            
            result = max(result, i-left+1)
        return result












        # '''
        # 4
        # 1,1,1,1 - 4
        # 1,1,2,2,  - 4
        # 1,2,1 - 3
        # 4

        # 1,1,2,2,3,3,3,3,4
        
        # fruit type dic is empty set
        # iterate over teh fruits
        # if fruit tyep is not in \dict and len(dict) == 2:
        #     while len(set) < 2:
        #         decrement count from dict for the start index fruit type
        #         if dict value is 0
        #             remove key
        #         start+=1
        #     add new fruit type
        #     and calculate the max_length end-start+1
        # retyrn max_length
        # TC O(n) space = O(1)
                

        # add to the dictions
        
        # '''
        