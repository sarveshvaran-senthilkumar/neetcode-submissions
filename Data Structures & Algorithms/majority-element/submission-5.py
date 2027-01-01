class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        highest=0
        count=0
        for i in nums:
            if count==0:
                highest=i
            
            if i==highest:
                count+=1
            else:
                count-=1
        return highest
            