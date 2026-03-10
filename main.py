list1=[2,4,6]
list2=[1,5,7]
result=map(lambda x,y:x+y,list1,list2)
print("sum of the lists")
print(list(result))

numbers=[1,2,3,4,5]
def sq(n):
    return n*n
square=list(map(sq,numbers))
print("the square of numbers in the list")
print(square)