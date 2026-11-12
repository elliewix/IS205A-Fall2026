import json

# copy this over from tuesday
def format_apa_citation(citation):
    # 1. format the citation fields into a string
    formatted_citation = citation["author"] + ". (" + str(citation["year"]) + "). " + citation["title"] + "."
    #2. print it
    print(formatted_citation)

# read in the references from disk
refs_file = open("refs.json", mode="rt", encoding="utf-8")
# refs = refs_file.read() # this won't work because it gives us a string
refs = json.load(refs_file) # this is what we want, gives a dictionary
refs_file.close()


print(refs)
print(refs["camelot"])

# let's search for entries using tags
# query = "history"
query = input("What tag are you searching for? ") # input() makes our program interactive! but it will return *exactly* what you type in
for nickname,data in refs.items():
    #print(nickname, data)
    if query in data["tags"]:
        print(nickname)
        format_apa_citation(data)
