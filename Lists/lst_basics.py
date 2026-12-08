#here in this tutorial we will be discussing about the lists
#so what if i want to store a student 6 subject marks

#I can say 

Student1="Doom"
sub1=90
sub2=91
sub3=92
sub4=95
sub5=96
sub6=100    

#So we have stored one person data here but it has taken 
#multiple variables to get stored 
#so what if i have 5 students and each student has their own 
#subject grades 

#let us consider i have 5 students where each one of them 
#has a grade or final percentage

sut1="Ram"
grade1=99.3

stu2="Shyam"
grade2=85.23

stu3="Maruti"
grade=98.59

stud4="Sita"
grade4=100.00

std5="getha"
grade5=92.2

#we have stored here the five candidates list what if i have 50 candidates
#what if i have 100 candidates... we cant store them in 100 variabels
#its too tedious task to happen

#So in that case we use the concept called Lists 
#lists are the containers which can hold the multiple data in an contigeous manner
#where they can be access by their positions 

students=["Ram","Shyam","Maruti","sita","getha"]
grades=[99.3,85.23,98.59,100.00,92.2]

#so now in two variables we have holded the data of 5 students
#and in another variable their grades

#we can access the student data with the help of their positions
#called index

#the first element of the student is:
print(students[0])
#where 0 is the first index/ position of the first element

#why we need the above concept of list
#if we want to take the avg grade per student individually 
#then we need to add each individual element and divide it by number of people
#what if another student is added ? in that case manually we have to enter
#the data but lists provide a better soluton for this

avg_grade=sum(grades)/len(students)

print("The avg grade of students is : ",avg_grade)

#even though a new student / grade is added we can add them in the list as well

#SO IN SHORT IF WE HAVE THE LARGE AMOUNT OF DATA WHICH IS RELATED THEN WE CAN
#USE THE CONCEPT OF LISTS...

#So these are called collections/data strutures 
#the way we organize and store and collect and modify the data is defined in 
#the collections

#In Python we have three kinds of Collections
#Sequences - String, list, tuple
#Mapping   - dictonary
#Sets      - Set, fronzenset

#String - It is an orderd,immutable sequence of characters

#list-ordered,mutable collection which can contain mixed data types
#differnet data types at one place can be happend / same data types at one place...

#Tuples -Ordered,immutable collections which does same things as list but immutable


#Dictonary - insertion-orderd(3.7version) which is used to store key-pair values....

#set- items here are unordred and unique elements are stored here itself... no duplicates allowed and mutable as well

#forozenset - it is the immutable version of the set 




#Python Lists 

#lists are dynamic data structures used to store an ordered collection of items
#They are dynamic resizeable and capable of storing multiple data types 
#where they are stored in square brackets and they are the comma separated values are stored


#syntax for creating an list is lst_name=[]  where square bracket means we are storing a list 


names=["Scarlet Witch","Cleya","Dr Strange","Loki"]
print("The first elements  : ",names[0])

#we can also use the list() contructor method which is used to create list

cont=list((1,2,3,4))
print("This is a container which is used list method to store : ",cont)

#how to initalize and assign values to list 

Employee_name=[] #This declares an empty list in python which has garbage values in it 

#if i want to assign all the list values to a deafult value then we can do as below

company_name=[0]*5

print(company_name)

#so in the above statement i have initalized all the list values by default to zero where i have mentioned
#the size of the list as well so if we want to initalize all values to zero then we can do so by 
#list_name=[value]*size as the syntax

#now let us see how we can fill different values in list

movie_list=["Avengers","Avengers-Age of Ultron","Avengers- Infinity War","Avengers - Endgame","Avengers-doomsday"]
print(movie_list)
siz=len(movie_list)
print("The size of the list is : ",siz)
#so in the above statement we have pre initalized the values and we can find the length of the string using len() method


#using input function how can i take the list input

#For integers and floating points we use a particular function called map function 

inp=list(map(int,input("Enter the numbers seprated by space : ").split()))

print(inp)

#OR for definative size input we can ask the user a size first and then take the input value one 
#by one 

#if we want an integer type of variable as an input we need to use int() function 
def lst_inp(arr,max_limit):
    for i in range(0,max_limit):
        inp=int(input("Enter a value : "))
        arr[i]=inp

    return arr


inp_size=int(input("Enter the size of the list : "))
sal_lst=[0]*inp_size
ans=lst_inp(sal_lst,inp_size)

print(ans)

#There is also an another way of taking input to a string called append method where we can add an 
#element at the end of the list

#lst_name.append(value)

#List has some tasks/operations to perform 

#1)Adding elements 
#2)Acessing elements
#3)updating elements
#4)removing elements

#if in default we add any items to the list they will be added to the end of the list

#Lists can be of any data type 
# example : 
list1=["Doom","Thanos","Knull"] #string type
list2=[1,23,4,5,6] #numeric type 
list3=[True,False] #boolean type


print(type(list1))
print(type(list2))
#This type function is used to print the type of the list..




