# # # # # for i in range(0,10):
# # # # #     print('hai', i)
# # # # #     if i > 5:
# # # # #         print('apel', i)
# # # # #         break

# # # # for i in range(0,10):
# # # #     if i==5:
# # # #         print('apel', i)
# # # #         print('pisang')
# # # #     print('hai', i)
# # # #     continue

# # # a = True
# # # while a:
# # #     print('a')
# # #     a= False

# # def tambah(a,b):
# #     for j in range(a, b):
# #         print('hai')

# # for i in range(0, 9):
# #     tambah(i, i+2)


# # n = 5 
# # for i in range(1, n+1):
# #     print("*" * i)

# # n = 5
# # i = 1
# # while i <= n:
# #     print("*" * i)
# #     i +=1

# n = 1
# i = 5
# while i >= n:
#     print("*" * i)
#     i -=1


n = 5 
i = 1
while i <= n:
    print(" " * (n - i) + "*" * (2 * i - 1))
    i += 1
