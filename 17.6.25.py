'''Implement a function closest_neighbor that, given a list of points in the (x, y) format, returns the pair of closest points 
(according to the usual notion of distance of points on the plane), listing the pair in the same relative order as in the list. 
If the list has fewer than two elements, return None.''''''
import math 
def distance(c1,c2):
    dist = math.sqrt((c2[1]-c1[1])**2+(c2[0]-c1[0])**2)
    return dist
def closest_neighbor(points):
    if len(points)<2:
        return None
    closest_pair=None
    min_dist=float('inf')
    for i in range(len(points)):
        for j in range(i+1,len(points)):
            d=distance(points[i],points[j])
            if min_dist>d:
                min_dist=d
                closest_pair=(points[i],points[j])
    return closest_pair

points = [(0, 0), (2, 3), (1, 1), (4, 4)]
pair=closest_neighbor(points)
print(pair)'''

'''print(closest_to_zero([7, -3, -1, 2]))  # Output: -1''''''
closest_to_zero=[7, -3, -1, 2]
min=float('inf')
for i in closest_to_zero:
    if(abs(min)>abs(i)):
        min=i'''

'''lambda'''
'''concatinate ur first and last name using a function'''
#without lambda
def fun(fn,ln):
    name=fn+" "+ln
    return name
store=fun("dipali","vadhri")
print(store)
#with lambda
store1=lambda a,b:a+" "+b
a="dipali"
b="vadhri"
print(store1(a,b))

'''Write a function that merges two lists by alternating elements. If one list is longer, add the remaining elements at the end.
Input:
[1, 3, 5], [2, 4, 6, 8]
Output:
[1, 2, 3, 4, 5, 6, 8]'''

def fun(list1,list2):
    result=[]
    len1=len(list1)
    len2=len(list2)
    min_length=min(len1,len2)
    max_length=max(len1,len2)
    remaining_length=max_length-min_length
    for i in range(min_length):
        result.append(list1[i])
        result.append(list2[i])
    return result 
print(fun([1, 3, 5], [2, 4, 6, 8,9,10,11]))
