class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        
        num1=sorted(nums)
        ans=[]
        for i in range(len(nums)-2):
            if i>0 and num1[i]==num1[i-1]:
                continue
            left=i+1
            right=len(nums)-1
            while left<right:
                su=num1[left]+num1[i]+num1[right]
                if(su==0):
                    ans.append([num1[i],num1[left],num1[right]])
                    right-=1
                    left+=1
                    while left<right and num1[left]==num1[left-1]:
                        left+=1
                    while left<right and num1[right]==num1[right+1]:
                        right-=1
                elif su<0:
                    left+=1
                else:
                    right-=1
        return ans
        
