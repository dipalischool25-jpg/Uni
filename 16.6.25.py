'''Write a function ziplist that, given two lists, produces a list of pairs, with the first element of the 
pair coming from the first list, and the second from the second list. The output list of pairs must be as 
long as the longest of the input lists, and the missing elements from the shorter input list give rise to 
None in the output list.
'''
'''def zipList(list1,list2):
    list3=[]
    longest=max(len(list1),len(list2))
    for i in range (longest):
        if i < len(list1) :
            a= list1[i]
        else:
            a=None
        if i < len(list2):
            b=list2[i]
        else:
            b=None
        list3.append((a,b))
    return list3
list1=[1,2,3]
list2=[5,6,7,8]
list3=zipList(list1,list2)
print(list3)

Write a function unziplist(pairs) that takes a list of 2-element tuples and returns two separate lists:
one containing all the first elements, and the other containing all the second elements.

def unziplist(pairs):
    first_elements = []
    second_elements = []
    
    for i in range(len(pairs)):
        if pairs[i][0]!=None:
            first_elements.append(pairs[i][0])
        if pairs[i][1]!=None:
            second_elements.append(pairs[i][1])
    return first_elements, second_elements

pairs=[(1, 5), (2, 6), (3, 7), (None, 8)]
l1,l2=unziplist(pairs)
print(l1)
print(l2)'''

'''Write a function threeormore that, given an input list, outputs the set of list elements that occur 3 or more times'''
def threeormore(list1):
    set1=set()
    for i in list1:
        if list1.count(i)>=3:
            set1.add(i)
    return set1
print(threeormore([1,2,3,4,4,4,4,4,3,3,3,2,1,2,3,4,5]))

