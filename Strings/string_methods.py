#Here we will discuss about the string method's

word="victor von doom"

#let us consider this is our string so string functions are used to 
#operate update or to do somepartions on the string value to get a good output


#they are inbuilt methods which are used to sepcifically operate on string
# str_var.method_name()  is the general way to call the methods on the string


#UPPER() method 
#this method is used to convert a string value characters into upper case
#and return a new string value original remains the same 


new_word=word.upper()

print("The new updated uppercase of our word is : ",new_word)

#what if again i want to convert the new_word string to lower case we can do that 

#LOWER() method
print(new_word.lower())


#we also have a title case where start letter of a each word in the title will be capital
#TITLE() method
print(new_word.title())


#CAPITALIZE() method.
#This is a function where the start character /letter beacomes capital letter.
print(new_word.capitalize())


#TRIM() method
#TRIMMING THE EXTRA SPACES in a string

txt="   Avengers dooms day is coming at Dec 16 2026    "

print("The original string without any modification : ",txt )

print(txt.strip())#strips all the places and return a clean string 
print(txt.lstrip()) #This strips the left space out of the string 
print(txt.rstrip()) #This strips of the right extra space of the string and returns a new string



#finding a word counting its repitations and finding a particular word start index and return

#FIND() method
#Syntax : find("Substring",start,end)

#Substring is the string that we want to find

#START and END are the parameters which can be helpful to narrow down the string search 
#by tarversing less and find the word quicker

#START is Exclusive 
#END is inclusive

Sentence="X-men will be destroyed in Doom's Day by Doom"

print(Sentence.find("Doom"))
#so this find method is used to find a word in a string as a first appearence and returns 
#that word first letter index..

print(Sentence.find("Doom",24))
#now here the search starts from the index 24 and it gives a quicker output..


#COUNT() method 

#This is a method which is used to count the number of occurences of a word..or a particular
#substring repetation or count

#Syntax count("Substring",start,end)

#here the start and end sereves same purpose as the above example which are used to confine the
#search space of the searching method

print(Sentence.count("Doom"))
#This gives count of DOOM word in the alphabet..


#INDEX() method This method also does the same work as the method find which finds
# The first appearence of the substring in a string..

#But it raises VALUEERROR() if the substring is not found in the string 

print(Sentence.index("in"))

#find gives -1 as output if substring not found..
#index gives an error if substring is not found..


#Example :

email="vondoomgmail.com"

print(email.find("@"))

#the above statement gives -1 as value so we can operate with that value 

#but in same place if we use index we get an error..


#REPLACE() method 
#synatx : replace(old_Value,new_value,count)

#This is a method which is used to replace an old string with a new string 
#this method as well dosent modify the original string returns a new one instead 
#This method is case sensitive..


val="Luck is very rare rare these days"

new_val=val.replace("rare","obvious")

print(val)
print(new_val)

count_example="Apple Apple Apple "

#if i want to replace the Apple keyword..
print(count_example.replace("Apple","bananna",2))
#so the count makes that how many times the old word gets replaced by new word
#generlly the count is set to max of how many words are there those many are replaced..



#STRING METHODS CONDITION CHEKERS which returns
#boolean value...

#isalpha(checks all the characters are in alphabets) ,isalnum(chks for combination of alphanumeric)
#isdigit(checks for only numbers are there in a variable/string) ,islower(chks for lower_case),is_upper(chks for upper_case)
#isspace(checks for only spaces are present in a string)



#startswith() method  and endswith() method which checks weather our mentioned
#prefix within an particular index range does start with that value or end with that
#value is what they both look for

text2="HelloDoom"

new_text="1stvillianisdoom"

power="89"


print("Is text2 variable an alphabetic : ",text2.isalpha())

print("Is new_text an alpha numeric : ",new_text.isalnum())

print("Is power value holds a digit variable : ",power.isdigit())


#SPLIT() method (**IMP)
#based on seperators that are there in a string we divide the string into a collection

spl="Python is very fun to learn"
a=spl.split(" ")
print("The New splitted array is : ",a)


#What if there is a container an i want to make it back to a sentence 
ls=["Python","C++","Java"]

new_ls=",".join(ls)
print(new_ls)

#So here in this method we mention  "Separator".join(container)

#"".join(container_name) is the syntax


#FORMAT() method 
#which works as similar to f strings concept..
#but here the catch is that there is a concept of place-holders called positional placeholder nammed placeholder
# to make our string reable in a nice format


intro="Tony Stank"
age=45

mess="Hello World this  is {0} and my age is {1}".format(intro,age)
print(mess)


#DIFFERNECS between fstrings and .format() method
# f-strings are faster, shorter, and more readable than .format(), 
# while .format() is mainly useful when your string template 
# is defined before you have the values to fill it.


#String Immuntaibility old version of fomatting Raw strings 