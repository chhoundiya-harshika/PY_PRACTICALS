arr=[8,9,5,4,2,6,1]
# target=4
for i in range(len(arr)):
    for j in range(len(arr)-1-i):
        if arr[i]== arr[j+1]:
            arr[j],arr[j+1]=arr[j+1],arr[j]
print(arr[j+1])   
print(arr[j])   
        