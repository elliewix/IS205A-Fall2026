# mock up some data
# the general schema will be
# studentid : [list of fav classes]

classes = {}

stus = ['s_1', "s_2", "s_3", "s_4", "s_5"] # list of planned keys
for s in stus:
    classes[s] = []
print(classes)
# how do we add something into those lists?

print(classes['s_2'])
# these literally have the same ids as you see in the main one
# to prove it
for stu, class_list in classes.items():
    print(stu, class_list, id(class_list))
print("and s2's list is....", id(classes['s_2']))

# this also relates to why we don't use the is keyword
# for general equality
print('a' == 'a') # True, not shocking result
print(1 == 1) # also true
# used to work but they've changed things
# print('a' is 'a') # True
# print(1 is 1) # still true
# on immutable objects this works okay
# BUT
print([] == []) # this is true
print([1] == [1]) # also true
print([] is []) # False
# is keyword uses id() results to check
print(classes['s_1'] == classes['s_2'])
print(classes['s_1'] is classes['s_2'])
print(classes['s_1'], classes['s_2'], id(classes['s_1']), id(classes['s_2']) )

# let's add some stuff
classes['s_1'].append('is202')
classes['s_1'].append('is205')
print(classes)
classes['s_2'].append('is206')
classes['s_2'].append('is309')
print(classes)

# let's read in our data
infile = open('favclasses.txt', 'rt', encoding='utf-8')
lines = infile.readlines()
infile.close()
print(lines)

data = {}
for s in lines:
    s = s.strip() # get the newline off the line
    stuid, favclasses = s.split(" likes ")
    # print(stuid, favclasses)
    data[stuid] = favclasses.split(',') # a lucky match
    # vs below is the more real way
    # data[stuid] = []
    # for c in favclasses.split(','):
    #     data[stuid].append(c.upper())
print(data)