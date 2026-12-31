class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        for i in ransomNote:
            if i not in magazine:
                return False
            magazine=magazine.replace(i,"",1)#1 nly the first match is removed, leaving any duplicate copies of i in magazine untouched.
        return True