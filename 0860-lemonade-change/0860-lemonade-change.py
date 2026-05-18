class Solution:

    
    def lemonadeChange(self, bills: List[int]) -> bool:
        capital = 0 # 20
        fiveDollar = 0
        tenDollar = 0
        for i in range(len(bills)):
            if bills[i] == 5:
                fiveDollar += 1
            elif bills[i] == 10:
                if fiveDollar < 1:
                    return False
                fiveDollar -= 1
                tenDollar +=1
            else:
                if tenDollar > 0 and fiveDollar > 0:
                    fiveDollar -= 1
                    tenDollar -= 1
                elif fiveDollar >= 3:
                    fiveDollar -= 3
                else:
                    return False
        return True

        