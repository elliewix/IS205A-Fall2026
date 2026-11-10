
# Warnock, J. (1991). The camelot project.
citation1 = {
    "author": "Warnock, J",
    "year": 1991,
    "title": "The camelot project",
    "tags": ["history", "pdf", "file format"]
}

# Roelofs, G. (1997). Linux gazette: History of the portable network graphics (PNG) format
citation2 = {
    "author": "Roelofs, G",
    "year": 1997,
    "title": "Linux gazette: History of the portable network graphics (PNG) format",
    "tags": ["history", "png", "open source"]
}

#print(citation1) # not what professors want :(

def format_apa_citation(citation):
    # 1. format the citation fields into a string
    formatted_citation = citation["author"] + ". (" + str(citation["year"]) + "). " + citation["title"] + "."
    #2. print it
    print(formatted_citation)

format_apa_citation(citation1)
format_apa_citation(citation2)

# serialization -- transforming program data to be written to disk
# JavaScript Object Notation or JSON format is a way to serialize your data

import json
# open a file
citation_file = open("refs.json", mode="wt", encoding="utf-8")

# write out the data
json.dump(citation1, citation_file, indent=4)

## this won't work because it isn't valid JSON anymore
# json.dump(citation2, citation_file, indent=4)
## we have to write the whole object at once

# close the file
citation_file.close()

# we need to combine our two citation into one data structure
#citations = [citation1, citation2] # we could put them in a list
# I want to give them nicknames so they are easy to find
citations = {
    #"nickname": citation
    "camelot": citation1,
    "png": citation2
}

#print(citations) #prints our new dictionary

# query: how can I get the author for the camelot project?
print(citations)
print(citations["camelot"])
print(citations["camelot"]["author"])

# query: how can I get the year of the png paper?
print(citations["png"]["year"])

# save the nested dictionary (nicknames + data) to disk as JSON
with open("refs.json", mode="wt", encoding="utf-8") as f:
    json.dump(citations, f, indent=4)

# imagine we don't have our data structures defined anymore
# We can load them from disk using the json library
# this is our json infile pattern

# open the json file
citation_data = open("refs.json", mode="rt", encoding="utf-8")

# read and parse the contents -- if we update one of the records we will see it reflected here
citations_from_disk = json.load(citation_data)

# close the file
citation_data.close()

print(citations_from_disk)

# for thursday: how can we turn nicknames into formatted citations? how can we search for citations using tags?
