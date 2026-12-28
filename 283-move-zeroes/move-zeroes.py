class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        k=0
        left = 0
        for i in range(len(nums)):
            if nums[i]!=k:
                nums[left],nums[i] = nums[i], nums[left]
                left+=1
