# def second_largest(list):
#     max=0
#     sec_max=list[0]
#     for i in range(1,len(list)):
#         if sec_max>max:
#             max=sec_max
#             sec_max=list[i]
#     if max==sec_max:
#         return -1    
#     return sec_max

def second_largest(alist):
    alist.sort()
    if alist[len(alist)-1]==alist[len(alist)-2]:
        return -1
    return alist[len(alist)-2]

alist=[3,1,4,1,5,9,2,6]
# alist=[10,10,10]
# alist=[5,3]
# alist=[-1,-2,-3]


print(second_largest(alist))






