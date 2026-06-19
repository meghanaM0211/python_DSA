def insertion_Sort(arr):
    for i in range(1,len(arr)):
        key = arr[i]
        j = i-1
        while j>=0 and arr[j] >key:
            arr[j+1] = arr [j]
            j-=1
        arr[j + 1] = key
        print(arr)
    return arr

nums=[8,5,7,3,9,]
print(insertion_Sort(nums))