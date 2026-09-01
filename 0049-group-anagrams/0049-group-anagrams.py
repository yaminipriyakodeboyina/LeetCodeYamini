class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:


        '''
        [0]*26
        dict- add the string
        iterate each key amd addtto resulg
        '''
        pattern = defaultdict(list)

        for word in strs:

            code = [0]*26

            for char in word:
                code[ord(char) - ord("a")] += 1

            pattern[tuple(code)].append(word)
        # print(pattern)
        result = []
        for key in pattern:
            result.append(pattern[key])

        return result


        









        # d ={}
        # for word in strs:
        #     k = [0]*26
        #     for char in word:
        #         k[ord(char)-ord('a')] += 1
        #     codeString= "".join(str(k))
        #     d[codeString] = d.get(codeString,[])
        #     d[codeString].append(word)
        # result = []
        # for key in d:
        #     result.append(d[key])
        # return result

