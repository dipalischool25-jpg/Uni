'''Question:
You are given multiple student marks dictionaries. Each dictionary contains subject names as keys and marks as values.
Write a class StudentMarksMerger that allows adding multiple dictionaries and has a method merge_marks() that returns a new dictionary.

This new dictionary should map each subject to a set of all marks students got in that subject.

🎯 Example:
python
Copy
Edit
m1 = {"Math": 90, "English": 85, "Science": 80}
m2 = {"Math": 95, "English": 85, "History": 88}
m3 = {"Science": 80, "Math": 90}

# Expected result from merge_marks():
# {
#   'Math': {90, 95},
#   'English': {85},
#   'Science': {80},
#   'History': {88}
# }'''

class StudentMarksMerger:
    def __init__(self):
        self.marks = []
    def add_marks(self, marksDict):
        self.marks.append(marksDict)
    def merge_marks(self):
        marks1={}
        for m in self.marks:
            for key,value in m.items():
                if key not in marks1:
                    marks1[key]=set()
                marks1[key].add(value)
        return m