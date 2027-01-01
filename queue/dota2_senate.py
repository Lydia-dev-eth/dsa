class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        R=deque([])
        D=deque([])
        for i in range(len(senate)):
            if senate[i]=="R":
                R.append(i)
            else:
                D.append(i)
        while  R and  D:
            r = R.popleft()
            d = D.popleft()
            if r<d:
                R.append(r+len(senate))
            else:
                D.append(d+len(senate))
       
        return  "Dire" if D else "Radiant"
# time= O(n)
# space=O(n)

