from collections import deque

orders=deque()

n=int(input("enter the number of orders:"))

for i in range(n):
    order=input("enter food order:")
    orders.append(order)

    if orders:
        print("completed order:",orders.popleft())
    else:
        print("no orders available:")

    print("Remaining orders:",list (orders))        