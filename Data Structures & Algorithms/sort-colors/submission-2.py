class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
        left = 0
        i = 0
        right = len(nums) - 1

        def swap(i,j):
            temp = nums[i]
            nums[i] = nums[j]
            nums[j] = temp

        while i <= right:
            if nums[i] == 0:
                swap(left, i)
                left += 1
                i += 1
            elif nums[i] == 1:
                i += 1
            else:
                swap(right, i)
                right -= 1
    