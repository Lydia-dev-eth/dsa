class Solution:
    def decodeString(self, s: str) -> str:
        stack=[]
        current_string=""
        num=0
        for char in s:
            if char.isdigit():
                num = num * 10 + int(char)
            elif char=="[":
                stack.append((current_string,num)) 
                current_string=""
                num=0
            elif char=="]":
                prev,count= stack.pop()
                current_string= prev+ current_string*count
            else:
                current_string+=char
        return current_string
# time= O(n)
# space=O(n)
       
