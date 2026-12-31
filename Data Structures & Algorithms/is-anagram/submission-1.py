class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False

        
        str_a={}
        str_b={}


        for i in s:
          if i not in str_a:
            str_a[i]=0
          str_a[i]+=1  

        for j in t:
          if j not in str_b:
            str_b[j]=0
          str_b[j]+=1   


        return str_a==str_b     