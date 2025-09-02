# thislist = ["apple", "banana", "cherry"]
# print(len(thislist))

# thislist = ["apple", "banana", "cherry"]
# thislist.insert(2, "watermelon")
# print(thislist)

# thislist = ["apple", "banana", "cherry"]
# thislist[1:3] = ["watermelon"]
# print(thislist)


# thislist = ["apple", "banana", "cherry"]
# thistuple = ("kiwi", "orange")
# thislist.extend(thistuple)
# print(thislist)


# thislist = ["apple", "banana", "cherry"]
# for x in thislist:
#   print(x)

# thislist = ["apple", "banana", "cherry"]
# for i in range(len(thislist)):
#   print(i)



# fruits = ["apple", "banana", "cherry", "kiwi", "mango"]

# newlist = [x for x in fruits if "a" in x]

# print(newlist)  

# thislist = ["apple", "banana", "cherry"]
# mylist = thislist.copy()
# print(mylist)


# list1 = ["a", "b", "c"]
# list2 = [1, 2, 3]

# list3 = list1 + list2
# print(list3)
# thistuple = tuple(("apple", "banana", "cherry")) # note the double round-brackets
# print(thistuple)


# thistuple = ("apple", "banana", "cherry")
# y = ("apple",)
# thistuple -= y

# print(thistuple)

# fruits = ("apple", "banana", "cherry")

# (green, yellow, red) = fruits

# print(green)
# print(yellow)
# print(red)


# fruits = ("apple", "banana", "cherry", "strawberry", "raspberry")

# (green, yellow, *red) = fruits

# print(green)
# print(yellow)
# print(red)



# fruits = ("apple", "mango", "papaya", "pineapple", "cherry")

# (green, *tropic, red) = fruits

# print(green)
# print(tropic)
# print(red)

# tuple1 = ("a", "b" , "c")
# tuple2 = (1, 2, 3)

# tuple3 = tuple1 + tuple2
# print(tuple3)
# fruits = ("apple", "banana", "cherry")
# mytuple = fruits * 2

# print(mytuple)

# thisset = {"apple", "banana", "cherry"}

# x = thisset.pop()

# print(x)

# print(thisset)

# set1 = {"a", "b", "c"}
# set2 = {1, 2, 3}

# set3 = set1.union(set2)
# print(set3)


# set1 = {"a", "b", "c"}
# set2 = {1, 2, 3}

# set3 = set1 | set2
# print(set3)

# set1 = {"a", "b", "c"}
# set2 = {1, 2, 3}
# set3 = {"John", "Elena"}
# set4 = {"apple", "bananas", "cherry"}

# myset = set1 | set2 | set3 | set4
# print(myset)

# set1 = {"apple", "banana", "cherry"}
# set2 = {"google", "microsoft", "apple"}

# # set1.intersection_update(set2)
# set3 = set1.difference(set2)
# set4=set1-set2
# print(set4)
# print(set3)
# set1 = {"apple", "banana", "cherry"}
# set2 = {"google", "microsoft", "apple"}

# set3 = set1.symmetric_difference(set2)

# print(set3)
# set1 = {"apple", "banana", "cherry"}
# set2 = {"google", "microsoft", "apple"}

# set3 = set1 ^ set2
# print(set3)
# thisdict = dict(name = "John", age = 36, country = "Norway")
# print(thisdict)




# def tri_recursion(k):
#   if(k > 0):
#     result = k + tri_recursion(k - 1)
#     print('()()',result)
#   else:
#     result = 0
#   return result

# print("Recursion Example Results:")
# tri_recursion(6)
# x = lambda a : a + 10
# print(x(5))

# mystr = "banana"
# for iter in mystr:
#     print(iter)

# myit = iter(mystr)

# print(next(myit))
# print(next(myit))
# print(next(myit))
# print(next(myit))
# print(next(myit))
# print(next(myit))

# class MyNumbers:
#   def __iter__(self):
#     self.a = 1
#     return self

#   def __next__(self):
#     if self.a <= 20:
#       x = self.a
#       self.a += 1
#       return x
#     else:
#       raise StopIteration

# myclass = MyNumbers()
# myiter = iter(myclass)
# print('()()()',myiter)
# for x in myiter:
#   print(x)

# class Car:
#   def __init__(self, brand, model):
#     self.brand = brand
#     self.model = model

#   def move(self):
#     print("Driving",self.brand)

# class Boat:
#   def __init__(self, brand, model):
#     self.brand = brand
#     self.model = model

#   def move(self):
#     print("Sailing",self.brand)

# class Plane:
#   def __init__(self, brand, model):
#     self.brand = brand
#     self.model = model

#   def move(self):
#     print("Flying",self.brand)

# car1 = Car("Ford", "Mustang")       #Create a Car object
# boat1 = Boat("Ibiza", "Touring 20") #Create a Boat object
# plane1 = Plane("Boeing", "747")     #Create a Plane object
# # print('this is car', car1)
# for x in (car1, boat1, plane1):
#   x.move()


# import datetime

# # x = datetime.datetime.now()
# x = datetime.datetime(2020, 5, 17)

# y = datetime.datetime(2018, 6, 1)

# print(x)

# print(y.strftime("%B"))


# txt = "The rain in Spain"
# x = txt.split(" ")
# print(x)

# import re

# txt = "The rain in Spain"
# x = re.search("ai", txt)
# print(x) #this will print an object

# input_value = input("Enter a value: ")

# def even_or_odd(num):
#     if num % 2 == 0:
#         return "Even"
#     else:
#         return "Odd"
    
# if __name__ == "__main__":
#     try:
#         number = int(input_value)
#         result = even_or_odd(number)
#         print(f"The number {number} is {result}.")
#     except ValueError:
#         print("Please enter a valid integer.")

"""
Even or odd
"""
"""
inputValue=input('enter the value:- ')
def evenOrOdd(num):
    if num%2==0:
        return "even"
    else:
        return "odd"
    
if __name__=="__main__":
    try:
        number=int(inputValue)
        result=evenOrOdd(number)
        print(f'your number is {number} and it is {result}')
    except:
        print('Enter valid number')

"""

""" 
plaindrom or not

userInput=input('enter the string:- ')

def plaindromOrNot(str):
    try:
        plaindrom=str[::-1]
        if(plaindrom==str):
            return "palindrom"
        else:
            return "Not Plaindrom"
    except:
        print('integer are not allowed')


if __name__=="__main__":
    try:
        print('printing',userInput)
        checkInput=str(userInput)
        result=plaindromOrNot(checkInput)
        print(f'this is {result}')
    except:
        print('Invalid')
"""


'factorial Number'

"""
value=input('Enter the number:- ')
def factorial(num):
    result=1
    for i in range(2,num+1):
        result*=i
    return f'{num} fibonaci number is {result}'

if __name__=="__main__":
    try:
        userInput=int(value)
        result=factorial(userInput)
        print(result)
    except:
        print("invalid Input")


"""


'fibbonacci Series'

"""
inputValue=input('Enter the value:- ')

def fibonacciSeries(num):
    result=[]
    a,b=0,1
    for i in range(num):
        result.append(a)
        a,b=b,a+b
    return result

if __name__=="__main__":
    try:
        userInput=int(inputValue)
        result=fibonacciSeries(userInput)
        print(result)
    except:
        print('Invalid')
"""




"same anagram"
"""
1)
"Question:- 👉 Write a function that checks if two strings are anagrams (same letters, different order). Ignore spaces and case sensitivity.

✅ Example: "listen" and "silent" → True

Test Cases:

Input: "Listen", "Silent"
Output: True   # (ignoring case, both have same letters)

Input: "Hello", "World"
Output: False  

"""
"""
def anagramOrnot(str):
    firstElement=sorted(str[0].lower())
    for i in range(1,len(str)):
        sortedValue=sorted(str[i].lower())
        if(firstElement==sortedValue):
            return True
        else:
            return False


if __name__=="__main__":
    try:
        input=["Listen", "Silent"]
        print(anagramOrnot(input))
    except:
        print('Invalid Request')
"""


"""
2)
count Frequency 
Input= [1, 2, 2, 3, 3, 3]
Output= {1: 1, 2: 2, 3: 3}

Input= ["apple", "banana", "apple", "orange", "banana", "apple"]
Output= {"apple": 3, "banana": 2, "orange": 1}

def frequency(arr):
    hashMap={}
    print('this is hello',arr)
    for i in range(len(arr)):
        if arr[i] in hashMap :
            hashMap[arr[i]]+=1
        else:
            hashMap[arr[i]]=1
    return hashMap

if __name__=="__main__":
        value=[1, 2, 2, 3, 3, 3]
        result=frequency(value)
        print(result)
"""


""""""


"""
3)
remove duplicates

Input= [1, 2, 2, 3, 1, 4, 4]
Output= [1, 2, 3, 4]

Input= ["a", "b", "a", "c", "b"]
Output= ["a", "b", "c"]


def delDuplicate(arr):
    hashMap={}
    for i in range(len(arr)):
        hashMap[arr[i]]=1
    result=[]
    for key,value in hashMap.items():
       result.append(key)
    return result

if __name__=="__main__":
    input=["a", "b", "a", "c", "b"]
    print(delDuplicate(input))

second Solution:- 
 it is for relative order
def delDuplicate(arr):
    seen = set()
    result = []
    for x in arr:
        if x not in seen:
            result.append(x)
            seen.add(x)
    return result


"""


"""
4)
find the Second Largest

Input= [10, 20, 4, 45, 99]
Output: 45

Input= [5, 5, 5, 5]
Output: None 

def secondLargest(nums):
    uniqueVal=set(nums)
    sortedValue=sorted(uniqueVal)
    if len(sortedValue)==1:
        return None
    return sortedValue[len(sortedValue)-2]

if __name__=="__main__":
    input= [10, 20, 4, 45, 99]
    print(secondLargest(input))
"""



"""
5)
reverse the word

Input= "I love Python"
Output= "Python love I"

Input= "Data Science is fun"
Output= "fun is Science Data"

def reverseTheSentence(str):
    val=str.split()[::-1]
    return " ".join(val)

if __name__=="__main__":
    Input= "I love Python"
    print(reverseTheSentence(Input))

"""



"Phase 2):- "

"""
1) two sum
# nums = [2, 7, 11, 15], target = 9
# op=[0, 1]   # (2 + 7 = 9)

# nums = [3, 2, 4], target = 6
# op=[1, 2]   # (2 + 4 = 6)

def twoSum(nums,target):
    hashMap={}
    for i  in range(len(nums)):
        hashMap[nums[i]]=i
    for i in range(len(nums)):
        val=target-nums[i]
        if val in hashMap:
            if hashMap[val]!=0:
                return [i,hashMap[val]] 
    return []


if __name__=="__main__":
   nums = [3, 2, 4]
   target = 6
   print(twoSum(nums,target))
"""



"""
2) Merge Intervals
Input: [[1,3],[2,6],[8,10],[15,18]]
Output: [[1,6],[8,10],[15,18]]

Input: [[1,4],[4,5]]
Output: [[1,5]]



def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        result = []
        prev = intervals[0]
        for i in range(1, len(intervals)):
            if prev[1] >= intervals[i][0]:
                prev[1] = max(prev[1], intervals[i][1])
            else:
                result.append(prev)
                prev = intervals[i]
        result.append(prev)
        return result
"""



