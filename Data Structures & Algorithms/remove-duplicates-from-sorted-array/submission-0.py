class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
         
        dupeSet = set()

        right = len(nums) - 1
        while right >= 0:
            if nums[right] in dupeSet:
                nums.pop(right)
            else:
                dupeSet.add(nums[right])
            right -= 1
        return len(nums)

