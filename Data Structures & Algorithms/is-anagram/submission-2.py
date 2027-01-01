class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False

        
        stri={}
  


        for i in s:
          if i not in stri:
            stri[i]=0
          stri[i]+=1  

        for j in t:
          if j not in stri:
            return False
          stri[j]-=1   


        for k in stri:
            if stri[k]!=0:
                return False
        return True     