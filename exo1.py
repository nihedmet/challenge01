x=5
y=17
print("before swapping:")
print("x=",x)
print("y=",y)
x=x+y
y=x-y
x=x-y
print("after swapping:")
print("x=",x)
print("y=",y)
if x>y:
    print("x is greater than y")
elif x<y:
    print("x is less than y")
else:
    print("x and y are equal")