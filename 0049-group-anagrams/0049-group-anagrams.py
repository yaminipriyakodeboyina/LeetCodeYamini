class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d ={}
        for word in strs:
            k = [0]*26
            for char in word:
                k[ord(char)-ord('a')] += 1
            codeString= "".join(str(k))
            d[codeString] = d.get(codeString,[])
            d[codeString].append(word)
        result = []
        for key in d:
            result.append(d[key])
        return result

