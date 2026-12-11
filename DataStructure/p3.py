class Library:
    def __init__(self):
        self.books=[]

    def add(self,title):
        self.books.append(title)
        print(f"{title} is added")

    def remove(self, title):
        if title in self.books:
            self.books.remove(title)
            print(f"{title} is removed")
        else:
            print("No such book found")

    def search(self,title):
        if title in self.books:
            print(f"{title} is in library")
        else:
            print(f"Not there")

library=Library()

while True:
    print("1 to add, 2 to remove, 3 to search and 4 to exit")

    choice=int(input("enter ur choice"))

    match(choice):
        case 1:
            title=input("enter a book name to add")
            library.add(title)
        case 2:
            title=input("enter a book name to remove")
            library.remove(title)
        case 3:
            title=input("enter a book name to search")
            library.search(title)
        case 4:
            print("Library exited")
            break
        case _:
            print("Invalid")