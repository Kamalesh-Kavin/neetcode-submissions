class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2:
            return False
        target = total // 2
        if max(nums) > target:
            return False

        bits = 1
        mask = (1 << (target + 1)) - 1  # keep only sums <= target
        for n in nums:
            bits |= (bits << n) & mask
            if (bits >> target) & 1:
                return True
        return False