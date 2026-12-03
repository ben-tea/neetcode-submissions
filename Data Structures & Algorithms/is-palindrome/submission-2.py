class Solution:
    def isPalindrome(self, s: str) -> bool:
        # Filter string into only alphanumeric and lowercase. 


        front, back = 0, len(s) - 1;


        while(front < back):
            while not self.isAlphNum(s[front]) and front < back:
                front += 1
            while not self.isAlphNum(s[back]) and front < back:
                back -= 1

            if s[front].lower() != s[back].lower():
                return False
            front += 1
            back -= 1

        return True 

    def isAlphNum(self, c: str) -> bool:
        return (ord('A') <= ord(c) <= ord('Z') or
                ord('a') <= ord(c) <= ord('z') or
                ord('0') <= ord(c) <= ord('9'))


