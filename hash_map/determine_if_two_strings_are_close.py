class Solution:
    def closeStrings(self, word1: str, word2: str) -> bool:
        word1 =Counter(word1)
        word2 = Counter(word2)
        
        if word1.keys() != word2.keys():
            return False
        return Counter(word1.values()) == Counter(word2.values())
        

    
