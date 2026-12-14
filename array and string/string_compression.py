class Solution:
    def compress(self, chars: list[str]) -> int:
        index=0
        i=0
        while i<len(chars):
            count=0       
            let=chars[i]
            while i<len(chars) and let==chars[i]:
                count+=1
                i+=1
            chars[index]=let
            index+=1
            if count>1:
                for j in str(count):
                    chars[index]=j
                    index+=1
        return index
#time:O(n)
#space:O(1)
