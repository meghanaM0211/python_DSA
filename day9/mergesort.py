nums=[5,4,3,1,2]
"""def s(nums):
    if len(nums)<=1: return nums
    L=len(nums)
    left=nums[:L//2]
    right=nums[L//2:]   
    print(s(left),s(right))
    return nums

s(nums)"""

#mergesort
class solution:
    def sortArray(self,nums):
        if len(nums)<=1:
            return nums
        mid=len(nums)//2
        left=self.sortArray(nums[:mid])
        right=self.sortArray(nums[mid:])
        return self.merge_list(left,right)
    def merge_list(self,left,right):
        i,j=0,0
        res=[]
        while i<len(left)and j<len(right):
            if left[i]<right[j]:
                res.append(left[i])
                i+=1
            else:
                res.append(right[j])
                j+=1
        res.extend(left[i:])
        res.extend(right[j:])
        return res
obj = solution()

nums = [5,4,6,7,3,2,1]
print(obj.sortArray(nums))




