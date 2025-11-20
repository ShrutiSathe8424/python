# reading = open('demo.txt','r')
# print(reading.read())
# reading.close()

# with open('demo.txt','rb') as r:
#     print(r.read())

# with open('demo.txt','w') as w:
#     print(w.write("gg"))
# with open('demo.txt','a') as a:
#     print(a.write("hello"))
# with open('demo.txt','r') as r:
#     c=r.read()
#     print(c)
# with open("demo.txt", "x") as f:
#     f.write("This file was just created.")


# import os

# if not os.path.exists("demo.txt"):
#     with open("demo.txt", "x") as f:
#         f.write("This file was just created.")
# else:
#     with open("demo.txt", "r") as f:
#         print(f.read())

# try:
#     with open("demo.txt", "x") as f:
#         f.write("This file was just created.")
# except FileExistsError:
#     print("file already existed in system")
#     with open("demo.txt", "r") as f:
#         print(f.read())

def insertion_sort(arr):
    n=len(arr)
    for i in range( n):
       key=arr[i]
       j=i-1
       while j>=0 and arr[j]>key:
           arr[j+1]=arr[j]
           j=j-1
           arr[j+1]=key
    return arr
numbers=[12,11,13,5,6]
print("unsorted:",numbers)
print("sorted:",insertion_sort(numbers))        






