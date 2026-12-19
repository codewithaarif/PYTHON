
# # light = input("light : ")
# # if(light == "red"):
# #     print("stop")
# # elif(light == "yellow"):
# #     print("look")
# # elif(light == "blue"):
# #     print("ready")
# # else:
# #     print("light is broken")

# food = input("food :")
# print("sweet") if food == "cake" or food == "jalebi" else print("not sweet")

# age = int(input("age :"))
# vote = ("yes" , "No") [age < 18]
# print(vote)
# no = int(input("enter no. :"))
# if(no%2==0):
#     print("even")
# else:
#     print("odd")

# a ,b , c = 3, 4, 4
# print(a,b,c)
# if(a>=b and a>=c):
#     print(a)
# elif(b>=c ):
#     print("this is the first largest no. ",b)
# else:
# #     print(c)
# str = "my name is aarif i have to something this time otherwise"
# print(str.count("i"))
# movies = input()
# movies1 = input()
# movies2 = input()
# list = [movies , movies1, movies2]
# print(list)
# list = [1,3,3,4,3,1]
# copy_list = list.copy()
# if(copy_list == list):
#     print("list is palindrome")
# else:
#     # print("list in not palindrome")

# marks = [89,29,93,89,98,93,89]
# print(marks.sort())
# print(marks)

# collection = {1,2,3,4}
# print(collection)
# # print(type(collection))

# collection = set()
# print(type(collection))
# col = {1,2,3,3,4}
# col.add(28)
# print(col)

# print(type(col))


# num = [1,4,9,16]
# idx = 0
# while idx < len(num):
#     print(num[idx])
#     idx += 1
 
# def cal_avg(a,b,c):
#     sum = a+ b + c
#     avg = sum /3
#     print(avg)
#     return avg

# cal_avg(3,4,5)

# def print_hello():
#     print("hello bro ")

# print_hello()

# def convertor (dollar):
#      inr = dollar * 83
#      print(dollar, " usd =", inr , " inrr")

# convertor(17)

# def convertor(dollar):
#     inr = dollar * 83
#     print(dollar, "usd =", inr, "inr")

# # convertor(1)
# def fact(n):
#      if(n==1 or n==0):
#          return 1
#      return fact(n-1) * n

# print(fact(4))

# def calc_sum(n):
#      if(n==0):
#         return 0
#      return calc_sum(n-1) + n

# sum = calc_sum(4)
# print(sum)

f= open("demo.txt","r")
# data = f.read()
line1 =f.readline(4)
# print(data)
print(line1)
# print(type(data))
# print(type(data))
# f.close()

f = open("sample.txt", "w")
f.close()