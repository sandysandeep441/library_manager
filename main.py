from models import Book, Member, Magazine, DVD  # TODO: also import Magazine, DVD

Sandeep = Member("Sandeep", 1000)
Rajeev = Member("Rajeev", 1001, max_items=1)

book1 = Book("Python Programming", 1, "A. Rao")
magazine1 = Magazine("Tech Today", 3)
dvd1 = DVD("Inception", 4)
# 1. two member try to buy the same book, second should fail
try:
    Sandeep.borrow(book1)
    print("Sandeep borrowed:", book1.describe())
    Rajeev.borrow(book1)  # should fail: already borrowed
except ValueError as e:
    print("Could not borrow:", e)
#2. Rajeev tries to borrow a magazine, and DVD, fail due to limit  
try:
    Rajeev.borrow(magazine1)
    print("Rajeev borrowed:", magazine1.describe())
    Rajeev.borrow(dvd1)  # should fail: limit reached
except ValueError as e:
    print("Could not borrow:", e)
    
#3. Sandeep returns the book late, calculate fee
late_fee = Sandeep.return_item(book1, days_late=5)
print(f"Sandeep's late fee for {book1.title}: ${late_fee}")

#4 polymorphism: loop
items = [book1, magazine1, dvd1]
for item in items:
    print(item.describe())
    fee = item.late_fee(3)
    print(f"Late fee for 3 days: ${fee}")
    
print(f"Total library items: {Book.total_items}")  # should be 3


try:
    print(book1.__available)                  # wrong way: outside the class
except AttributeError as e:
    print("AttributeError:", e)

print("Is the book available?", book1.is_available()) 