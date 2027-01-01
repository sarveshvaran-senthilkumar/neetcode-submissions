class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        n=len(nums)
        sort_nums=sorted(nums)
        mid=n//2
        return sort_nums[mid]