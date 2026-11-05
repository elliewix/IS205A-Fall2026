
# s1 65 credit hours with is202, is204, is206, is205
total_crh = 65
is_classes = ['is202', 'is204', 'is206', 'is205']
data = {}
data['s1'] = {'crh': total_crh,
              'is_course_count': 0,
              'is_courses': []}
# ignore that the courses are already in a list
# we're pretending
print(data)
print(id(data['s1']['is_courses']))

for c in is_classes:
    # put the class num into the list? append()
    data['s1']['is_courses'].append(c)
    data['s1']['is_course_count'] += 1
    print(data['s1'])


l = ['a']
# m = l.copy() # this actually makes a copy
m = l # this just assigns a second variable name
print(l, m)
print(id(l), id(m))
l.append('b')
print(l, m)

# a very natural honest mistake
# prepopulation

my_ids = ['s1', 's2', 's3']
base = {'crh': 0, 'classes': []}
data2 = {}
for person in my_ids:
    data2[person] = base
print(data2)
data2['s2']['classes'].append('isOOPS')
print(data2)
for student in data2:
    print(id(data2[student]))

# so to fix this
# can't assign a mutable object
# or we need to use copy()

my_ids = ['s1', 's2', 's3']
base = {'crh': 0, 'classes': []}
data2 = {}
for person in my_ids:
    # data2[person] = base.copy() # one way
    data2[person] = {'crh': 0, 'classes': []} # another way
print(data2)
data2['s2']['classes'].append('isOOPS')
print(data2)
for student in data2:
    print(id(data2[student]))