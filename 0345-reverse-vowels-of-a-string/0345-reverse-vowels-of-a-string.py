class Solution:
    def reverseVowels(self, s: str) -> str:
        st=[]
        for i in s:
            if i in "AaEeOoUuIi":
                st.append(i)
        st.reverse()
        res=""
        x=0
        for j in s:
            if j not in "AaEeOoUuIi":
                res+=j
            else :
                res+=st[x]
                x+=1
            
        return res