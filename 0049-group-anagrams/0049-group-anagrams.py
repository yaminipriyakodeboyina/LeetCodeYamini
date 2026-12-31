class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:

        '''

        groupAnagrams

        return [[]]

        each string to a 26 codes

        itertae over the strings
            iterate over the chars
                create the code and assign the word dictionary 
        iterate to the dict and return the list of lists

        Time compleity O(strs*naxchar + O(26))
        space complety O(26)

        '''
        store = defaultdict(list)

        for word in strs:
            code = [0]*26
            for char in word:
                code[ord(char)-ord('a')] += 1
            store[str(code)].append(word)

        result = []
        for item, values in store.items():
            result.append(values)
        return result

            


        