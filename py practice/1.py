def containsNearbyDuplicate( nums, k):
        for j in range(len(nums)-1):
            for i in range(j+1,len(nums)):
                if nums[j] == nums[i] and abs(j-(i))<=k:
                    return True
        return False
nums = [1,0,1,1]
k = 1
print(containsNearbyDuplicate(nums,k))