# def my_fun():
#     x=300
#     print(x)
# my_fun()
# def my_fun():
#     x=400
#     print(x)
# my_fun()

##function inside function
# def my_fun():
#     x=200
#     def myinner_fun():
#         print(x)
#     myinner_fun()
# my_fun()

##python follow the legb rule l local e enclosing g global b  built in 

# def my_fun():
#     x=400
#     print(x)
# my_fun()
# def outer():
#         x=400
#         def inner():
#             print(x)
#         inner()
# outer()
# x=100
# def my_fun():
#     print(x)
# my_fun()
# x=100
# def my_fun():
#     global x
#     x=500
# my_fun()
# print(x)
