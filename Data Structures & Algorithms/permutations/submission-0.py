class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        #without recursion
        perms = [[]]
        for n in nums:
            new_p=[]
            for p in perms:
                for i in range(len(p)+1):
                    p_copy=p.copy()
                    p_copy.insert(i,n)
                    new_p.append(p_copy)
            perms=new_p
        return perms

        