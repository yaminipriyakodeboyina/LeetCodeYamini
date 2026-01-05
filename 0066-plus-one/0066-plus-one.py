class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        carry = 0
        for i in range(len(digits)-1,-1,-1):
            
            if i == len(digits)-1:
                result = carry + digits[i] + 1
            else:
                result = carry + digits[i]
            if result == 10:
                digits[i] = 0
                carry = 1
            else:
                digits[i] = result
                carry = 0
        if carry == 1:
            return [1] + digits
        return digits

        
        