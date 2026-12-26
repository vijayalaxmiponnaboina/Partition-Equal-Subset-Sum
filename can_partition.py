class Solution:
    def rec(self,i,add,nums,total,dp):
        if add==(total//2):
            return True
        elif i==len(nums):
            return False
        elif add>(total//2):
            return False
        if dp[i][add]!=-1:
            return dp[i][add]
            
        # take case
        take=self.rec(i+1,add+nums[i],nums,total,dp)

        # not take
        not_take=self.rec(i+1,add,nums,total,dp) 

        dp[i][add]=take or not_take
        return dp[i][add]

    def canPartition(self, nums: list[int]) -> bool:
        n=len(nums)
        if n==1:
            return False
        total=sum(nums)
        if total % 2 == 1:
            return False
        dp=[[-1 for j in range((total//2)+1)] for i in range(n+1)]
        return self.rec(0,0,nums,total,dp)
