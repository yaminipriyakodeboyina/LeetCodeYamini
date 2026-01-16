class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        ransomNoteHash ={}
        magazineHash ={}

        for c in magazine:
            magazineHash[c] = magazineHash.get(c,0) + 1
        for c in ransomNote:
            if c not in magazineHash:
                return False
            magazineHash[c] -=1
            if magazineHash[c] < 0:
                return False
        return True


