class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
        counts = [0] * 3
        for n in nums:
            counts[n] += 1
        
        k = 0

        for color in range(3): # goes through each number
            for _ in range(counts[color]): # assigns all the counts of the number
                nums[k] = color
                k += 1


        
        
        