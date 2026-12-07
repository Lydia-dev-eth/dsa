class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        if str1 + str2!= str2+str1:
            return ""
        length= gcd(len(str1),len(str2))
        return str2[:length]
# time: O(len(str1+str2))
# space: O(len(str1+str2))
