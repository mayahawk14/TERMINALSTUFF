head = [1,2,3,4,5]
def middleNode(head):
    list = []
    item_cur = my_linked_list.first
       while item_cur is not None:
           print(item_cur.item)
           item_cur = item_cur.next 
    while head.next in head:
        if x >= head[int((len(head)-1)/2)]:
            list.append(x)
        else:
            continue
    return list

print(middleNode(head))


#Input: nums = [1,2,3,4]
#Output: 3
#Explanation: We have 3 arithmetic slices in nums: [1, 2, 3], [2, 3, 4] and [1,2,3,4] itself.


def canConstruct(self, ransomNote, magazine):
    revRansomNote = ransomNote [::-1]
    revMagazine = magazine [::-1]
    for x in range(0,len(ransomNote)):
        if ransomNote[x] == magazine[x] and revRansomNote[x] == revMagazine[x]:
            boo = True
        else:
            boo = False
    return boo

import random
nums = [3,2,3]
target = 6

def twoSum(nums, target):
    targNums = []
    for x in range(0,len(nums)):
        if nums[x] + nums[x+1] == target:
            targNums.append(x)
            targNums.append(x+1)
            return targNums
        else:
            pass

l1 = [2,4,3]
l2 = [5,6,4]
def addTwoNumbers(l1, l2):
    L1 = l1 [::-1]
    L2 = l2 [::-1]
    
    s = [str(i) for i in L1]
    res = int("".join(s))

    print(res)

    t = [str(i) for i in L2]
    ras = int("".join(t))
    L3 = res + ras
    rus = str(L3) [::-1]
    l3 = []
    for x in rus:
        l3.append(x)
    return l3
    

addTwoNumbers(l1,l2)


A = ["a","b","c"]
B = ["x","y"]
C = [5,10]


def cartesianMulti(list1, list2, list3):
    for x in list1:
        for y in list2:
            for z in list3:
                return x,y,z

#cartesianMulti(C,A,B)

#A = [1,4,8,16]
#B = [2,4,16,32,64]

def union(list1, list2):
    unionizedList = []
    for x in list1:
        unionizedList.append(x)
    for y in list2:
        if y in list1:
            continue
        else:
            unionizedList.append(y)
    return sorted(unionizedList)

#union(A,B)

def intersection(list1, list2):
    intersectionedList = []
    for x in list1:
        if x in list2:
            intersectionedList.append(x)
    return intersectionedList



def difference(list1, list2):
    differenceList = []
    for x in list1:
        if x in list1 and x in list2:
            continue
        else:
            differenceList.append(x)
    
    print(differenceList)

#difference(A,B)
#difference(B,A)

#A = {2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97}
#B = [4,7,9,11,13,14]
#C = [3,4,5,6,7,8,9,10]

A = [1,4,5,6,8,11,12,13]
C = [2,5,6,7,9,12,13,14]
B = [3,4,6,7,10,11,13,14]

print(intersection(union(C,B),A))
print(intersection(intersection(C,B),A))
print(union(intersection(C,B),A))
print(union(union(C,B),A))
