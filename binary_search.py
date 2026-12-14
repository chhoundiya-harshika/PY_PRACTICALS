arr=[1,4,5,7,9,3,2,6]
target=6
low=0
high=len(arr)-1
while low<=high:
    mid=(low+high)//2
    if arr[mid]==target:
        print("element found:",target)
        break
    elif arr[mid]<target:
        low=mid+1
    else:
        high=mid-1
