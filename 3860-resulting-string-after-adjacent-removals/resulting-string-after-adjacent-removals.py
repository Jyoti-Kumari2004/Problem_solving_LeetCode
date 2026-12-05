class Solution:
    def resultingString(self, s: str) -> str:
        st=[]
        for ch in s:
            if not st:
                st.append(ch)
            elif (ord(st[-1])-ord('a'))%26==(ord(ch)-ord('a')-1)%26 or (ord(st[-1])-ord('a'))%26==(ord(ch)-ord('a')+1)%26:
                st.pop()
            else:
                st.append(ch)
        return "".join(st)

            