class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        hashmap = {0:0,1:0,2:0}
        for i in nums:
            hashmap[i] = hashmap.get(i,0)+1
        l=0
        for i,j in hashmap.items():
            for k in range(j):
                nums[l]=i
                l+=1
        return nums
        