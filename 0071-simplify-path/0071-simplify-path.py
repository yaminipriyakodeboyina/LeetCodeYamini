class Solution:
    def simplifyPath(self, path: str) -> str:
        stack = []
        pathSplit = path.split('/')

        for s in pathSplit:
            if s == ".":
                k=0
            elif s== "..":
                if stack:
                    stack.pop()
            elif len(s.strip()) > 0:
                stack.append(s)
        # stack =  stack
        result = "/".join(stack)
        return "/"+result

        
#         '''
#         length of the path
#         loop from back to front of the sgtring
#         if char is /
#         take out the chars till next /
#         if / see the curr if nothing, .,  skip
#         if .. set flag removenext
#         if somethingelse with removenext do nothing
#         if something without removenext  append first
#         "".join(str)
#         '''
        
#         '''
#         stack
#         split by '/'
#         iterate over them
#         if valid word add in tsack
#         . or ""
#         do nothing
#         if ".."
#         pop
#         '/'+join tsring with "/"
#         '''
        
#         stack = []
        
#         for s in path.split('/'):
#             if s == "..":
#                 if stack:
#                     stack.pop()
#             elif s == "." or s == "":
#                 continue
#             else:
#                 stack.append(s)
#         return '/'+'/'.join(stack)
    
    
# path = "/../home/"

# s = Solution()
# print(s.simplifyPath(path))
        
        
        
        
        