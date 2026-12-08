class Solution:
    def reverseVowels(self, s: str) -> str:
        list1 = list(s)
        vowels = {'a','e','i','o','u','A','E','I','O','U'}

        i = 0
        j = len(s) - 1

        while i < j:
            if list1[i] in vowels and list1[j] in vowels:
                list1[i], list1[j] = list1[j], list1[i]
                i += 1
                j -= 1

            elif list1[i] not in vowels:
                i += 1

            elif list1[j] not in vowels:
                j -= 1

        return "".join(list1)
