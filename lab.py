from collections import deque

book={}

book_ids=set()

 # Add books
n =int(input("enter the number of books:"))

for i in range(n):
    bid=input("enter the book id:")
    if bid in book_ids:
        print("duplicate ID!:")
        continue

    tital =input ("entar book name:")
    book[bid]=tital
    book_ids.add(bid)

    #search book
    history=[]
    bid=input("enter ID to Search:")

    if bid in book:
        print("book found:",book[bid])
        history.append(bid)

    else:
        print("book not found:")
        
        #queue
        requests=deque()
        requests.append(bid)
        print("birrow request:",requests.people())
        #stack
        if history:
            print("privious search:",history.pop())

        #linked list
        class node:
          
          def __init__(self ,tital):
           self.tital=tital
           self.next=None

          first=node("java basic:")
          second=node("human life:") 
          first.next=second
          print("linked list:",first.tital,second.tital)

          #Tree

          catagories ={
              "library":{
                "science":["java basic"],
                "history":["human life"]
             }

          }

          print("catagories:",catagories["library"])
 