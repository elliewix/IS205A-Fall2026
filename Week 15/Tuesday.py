# working with csvs

text = "hello my fellow humans who appear to be not sick"
words = text.split()

# print(words)
# for w in words:
#     # word, length of word, "long", "short", first letter
#     print(w, len(w), len(w) > 4, len(w) <= 4, w[0])

# from here we can start assembling the data
# to write a csv in core python you need two things:
# 1) a 1D list of headers
# 2) a 2D list of rows
print(words)
# # create your headers
# headers = ['word', 'word_len', 'long', 'sort', 'first_letter']
# # list accumulator pattern to collect rows
# for w in words:
#     # word, length of word, "long", "short", first letter
#     # start by making your printed result a list
#     # print(w, len(w), len(w) > 4, len(w) <= 4, w[0])
#     row = [w, len(w), len(w) > 4, len(w) <= 4, w[0]]
#     print(row)

headers = ['word', 'word_len', 'long', 'sort', 'first_letter']
# list accumulator pattern to collect rows
rows =  []
for w in words:
    # print(w, len(w), len(w) > 4, len(w) <= 4, w[0])
    row = [w, len(w), len(w) > 4, len(w) <= 4, w[0]]
    rows.append(row) # collect the rows

# messing with headers to prove a point
headers = ['word', 'word, length', 'long', 'sort', 'first_letter']

print(rows)
# once I have my pieces: headers and data, only now can I write out the CSV
import csv
csvout = csv.writer(open('worddata.csv', 'wt'))
csvout.writerow(headers) # singular gets headers
csvout.writerows(rows) # plural gets all rows
# actually don't need to close this