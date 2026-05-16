def sum_pairs(arr,target):
    list=[]
    for i in range(len(arr)):
        for j in range(i+1,len(arr)):
            if arr[i]+arr[j]==target:                
                list.append([arr[i],arr[j]])
    return list

arr=[1,2,3,4,5]
target=5
# arr=[2,7,11,15]
# target=9
# arr=[1,2,3]
# target=10
print(sum_pairs(arr,target))