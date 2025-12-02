class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
#       construct the dictionary that give possible letter
#       backtracking with base case word len  == len(input)
#       loop through input neighbors add and backtrack remove


        letters = {"2": "abc", "3": "def", "4": "ghi", "5": "jkl", 
                   "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"}
    
        def backtrack(i, path):
            
            if len(digits) == len(path):
                ans.append("".join(path))
                return 
            for letter in letters.get(digits[i],""):
                path.append(letter)
                backtrack(i+1, path[:])
                path.pop()
        ans = []
        backtrack(0, [])
        return ans
        
                



#         if len(digits) == 0: 
#             return []
#         d={"2":"abc","3":"def","4":"ghi","5": "jkl","6":"mno","7":"pqrs","8":"tuv","9":"wxyz"}
#         global res
#         res=[]
#         def builds(digits,level,s):
#             if len(digits)==level:
#                 res.append(s)
#             else:
#                 digit=digits[level]
                
#                 for i in d[digit]:
#                     rs=s+i
#                     builds(digits,level+1,rs)
#         s=""
#         builds(digits,0,s)
#         return res
         # If the input is empty, immediately return an empty answer array
        # if len(digits) == 0: 
        #     return []
        
#         # Map all the digits to their corresponding letters
#         letters = {"2": "abc", "3": "def", "4": "ghi", "5": "jkl", 
#                    "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"}
        
#         def backtrack(index, path):
#             # If the path is the same length as digits, we have a complete combination
#             if len(path) == len(digits):
#                 combinations.append("".join(path))
#                 return # Backtrack
            
#             # Get the letters that the current digit maps to, and loop through them
#             possible_letters = letters[digits[index]]
#             for letter in possible_letters:
#                 # Add the letter to our current path
#                 path.append(letter)
#                 # Move on to the next digit
#                 backtrack(index + 1, path)
#                 # Backtrack by removing the letter before moving onto the next
#                 path.pop()

#         # Initiate backtracking with an empty path and starting index of 0
#         combinations = []
#         backtrack(0, [])
#         return combinations
        
        