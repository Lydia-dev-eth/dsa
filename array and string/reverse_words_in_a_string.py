class Solution:
    def reverseWords(self, s: str) -> str:
        list_s=s.split()
        i,j=0,len(list_s)-1
        while i<j:
            list_s[i],list_s[j]=list_s[j],list_s[i]
            i+=1
            j-=1
        return " ".join(list_s)
        
        
