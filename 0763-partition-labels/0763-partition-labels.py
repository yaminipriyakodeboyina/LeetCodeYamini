class Solution:
    def partitionLabels(self, s: str) -> List[int]:
       
       
       
        '''
        dict has char -> [start,end]
        iterate over the s:
        if element in dict
            update end as max(end, i)
        else:
            add char -> [i,i]

        for char in s:
            get interval for char
            merge intervals in oreder of char in s
        result has intervals after merge
        cal 
        end-start+1 and append to new list and return
        '''
        # ch ={}

        # for i in range(len(s)):
        #     ch[s[i]] = i

        
        # start =0
        # end = 0
        # result = []
        # for i in range(len(s)):
        #     end = max(end,ch[s[i]])

        #     if end == i:
        #         result.append(end-start+1)
        #         start = i+1
        # return result



        # ch = {}
        # n = len(s)
        # result = []

        # for i in range(len(s)):
        #     ch[s[i]] = i
        # end = 0
        # start = 0
        # for i in range(n):
        #     end = max(end, ch[s[i]])

        #     if end == i:
        #         result.append(end - start +1)
        #         start = i+1
        # return result


        d = {}

        for i,char in enumerate(s):
            d[char] = i
        result = []
        end = 0
        start =0
        for i, char in enumerate(s):
            end = max(end, d[char])
            if end == i:
                result.append(end-start+1)
                start=end+1
        return result
