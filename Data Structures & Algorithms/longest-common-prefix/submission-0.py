class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs:
            return ""
        
        out=""
        n=len(strs[0])
        for i in range(n):
            char=strs[0][i]

            for s in strs:
                if i>=len(s) or char!=s[i]:
                    return out
            
            out+=char

        return out

        