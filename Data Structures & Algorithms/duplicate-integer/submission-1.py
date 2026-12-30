class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        all=set()
        dup=set()
        for i in nums:
            if i in all:
              dup.add(i)
            all.add(i)
        if len(dup)!=0:
            return True
        return False        
        