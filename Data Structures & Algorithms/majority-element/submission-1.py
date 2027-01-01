class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        n=len(nums)
        sort_nums=sorted(nums)
        mid=n//2
        
        while sort_nums[mid]==sort_nums[-1] or sort_nums[mid]==sort_nums[0]:
            return sort_nums[mid]
        
        return 0