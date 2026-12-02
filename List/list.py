# # # sum and average of a list

# # a=[10,20,30,40,50]
# # sum=0
# # for i in a:
# #     sum=sum+i

# # print("Sum : " ,sum)
# # print("Average : ",sum/len(a))

# ##

# a=[1,45,23,89,45,90,12,36,82]

# largest=a[0]
# second_largest=a[0]

# for i in a:
#     if i>largest:
#         second_largest=largest
#         largest=i
#     elif i<largest and i>second_largest:
#         second_largest=i

# print(largest)
# print(second_largest)

##Checking sorted or not

# a=[1,2,3,4,6]

# for i in range(len(a)-1):
#     if a[i]<a[i+1]:
#         continue
#     else:
#         print("Your list is not not sorted")
#         break

# else:
#     print("Your list is sorted")

# ## LEFT ROTaTION

# a=[10,20,30,40,50,60]

# #after rotation a=[20,30,40,50,60,10]

# for i in range(len(a)-1):
#     a[i],a[i+1]=a[i+1],a[i]


# print("Left Rotation" , a)

# RIGHT ROT by k
a=[10,20,30,40,50,60]

for i in range(len(a)-1,0,-1):
    a[i],a[i-1]=a[i-1],a[i]


print("Left Rotation" , a)