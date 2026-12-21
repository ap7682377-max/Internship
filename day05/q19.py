#Q19. Write a program to check whether a list is sorted in ascending order.

def fun6():
    n=int(input("Enter the number of elements: "))
    list=[]

    for i in range(n):
        list1=int(input("Enter the elements:"))
        list.append(list1)

        print(f"list1 = {list}")
        print("-" * 80)
        list.sort()
        print("List after sort:")
        print("list ={list}")
        print("-" * 80)

fun6()


