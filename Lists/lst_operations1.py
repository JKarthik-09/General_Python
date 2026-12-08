#In this file we will be learning about the list 
#operations in detail 

#ACESSING ELEMENTS IN LISTS

list1=[1,2,3,4,5]

#list items are indexed so we can access using the 
#index number

#to access the last element we need to use 
#len function 

last_number=list1[len(list1)-1]
print("The last number of the list1 is : ",last_number)

#First item index is 0 always 0 in python 

print("The first element of the list1 : ",list1[0])

#negative Indexing 
#This means there are also negative indices that are there in python containers
#-1 will be the index of the last number

print(list1[-1])
#if last is one the last second will be -2 and so on till the first element

print(list1[-5])
#so now if we go with the negative indices we can see that the first element
#using neagtive indices can be accessed via 
# list_name[-(len(list))] this indexcing or concept we can use


#Like the substring concept in the strings we can slice a particular part
#of a string by accessing them using index numbers and print them 


#Example 
fruits=["Apple","Bannana","Gua","Watermelon","Grapes"]

#slice the list concept 
print("The sliced part of the string is : ",fruits[1:3])

#where the slice goes like this arr_name[start_index:end_index]
#where end is exclusive..

#what if we only want to mention end point 
print(fruits[:4]) #This prints 0,1,2,3 index element

#we can also mention the start point and print or access till the end point
print(fruits[2:])

#same we can do that with negative indices as well
print(fruits[-1:-4:-1])


#print only odd index from range of 1 to 5

for i in range(0,len(fruits)):
     if i%2!=0:
         print(i,"th position  :",fruits[i])


#Check weather an element is present in the array or not 

snacks=["pizza","pan-cake","coke","fries"]

if "pizza" in snacks:
     print("Its there")

else:
     print("Nope its not avilable")


#in operator in lists is used to check weather an item is there in the list or not




#CHANGE OF ITEMS IN LIST (UPDATION)

ice_creams=["Strawberry","Vanilla","ButterScotch","Chocolate","Oreo"]

ice_creams[3]="Blackcurrent"

print(ice_creams)


#As we have already discussed that the icecreams is a list where elements can be modifiable
#we can also do as below

ice_creams[0:2]=["Kit-kat","Magnum"]

print(ice_creams)

#so here we can see that our array was replace with some other data via slicing we can also do this as well

#the length of the list dynamically gest adjusted as the elements added or removed 

ice_creams=ice_creams[0:4]
print(ice_creams)
print(len(ice_creams))
#we can see as above that in the ice_cream list we have changed the list by reducing a value where
#our list has been changed and last element got removed so as the length of the list is adjusted
#dynamically..




#APPEND THE ITEMS IN A LIST


#INSERT() method in lists
print(ice_creams)
ice_creams.insert(2,"Vanella")
print(ice_creams)

#insert is a method which is used to insert an element at an particular position without removing
#any data it just adjust the list by moving the other elements positions
#in short it inserts an item in list at a particular position

#APPEND() method which is used to add an element at the end of the list 
#append("value")
ice_creams.append("Black-Truffle")
print(ice_creams)

#after printing we can see that a new element called blacjk-truffle at the end of the list


#EXTEND() Method 
Subjects=["Math","Science","English"]
print(Subjects)
Subjects.extend(["French","Spanish"])
print(Subjects)

#so here we can observe that we have extended our list 
#so extend method is used to extend the list by adding the elements
#at the end of the list as lists are dynamic in nature they cane be 
#altered and modified

#Extend list takes tuples or any container at  the end of the list


#REMOVE THE ELEMENTS IN A LIST

print(ice_creams)

#Remove() method which is used to remove 
ice_creams.remove("Black-Truffle")
print(ice_creams)
#The remove() method removes the first occurrence of the element with the specified value.


Occupations=["Software-Engnieer","Govt-Employee","Bussiness-man","Priest"]

#POP() method
#which is used to remove a number based on the index if not mentioned any index by default last 
#value will be removed

print("Before the Usage of the pop method : ",Occupations)

Occupations.pop()
print("After the usage of the pop method : ",Occupations)

#we can see the the difference between before removal after removal we have used pop method 
#where by deafult last element will be removed if no index is there


Occupations.pop(1)
print(Occupations)

#THE DEL KEYWORD WHICH IS USED FOR DELETING AN ELEMENT IN THE LIST

#Use del when you want to remove items by index without needing the value back, 
# or when deleting multiple items at once.

print(Occupations)

del Occupations[1]

print(Occupations)

#if the index mentioned while using del keyword if it isn't there then we get an indexerror


#CLEAR() METHOD 
#This is a method which is used to clear the data in the whole list 

Occupations.clear()

print(Occupations)