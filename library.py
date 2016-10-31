#regex
import os
import re

caps = "([A-Z])"
chars = "([A-Z]|[a-z]|" ")"
marks = "([?]|[.]|[!]|[\])"
prefixes = "(Mr|St|Mrs|Ms|Dr)[.]"
suffixes = "(Inc|Ltd|Jr|Sr|Co)"
starters = "(Mr|Mrs|Ms|Dr|He\s|She\s|It\s|They\s|Their\s|Our\s|We\s|But\s|However\s|That\s|This\s|Wherever)"
acronyms = "([A-Z][.][A-Z][.](?:[A-Z][.])?)"
websites = "[.](com|net|org|io|gov)"

def split_into_sentences(text):
    text = " " + text + "  "
    text = text.replace("\n"," ")
    text = re.sub(prefixes,"\\1<prd>",text)
    text = re.sub(websites,"<prd>\\1",text)
    if "Ph.D" in text: text = text.replace("Ph.D.","Ph<prd>D<prd>")
    text = re.sub("\s" + caps + "[.] "," \\1<prd> ",text)
    text = re.sub(acronyms+" "+starters,"\\1<stop> \\2",text)
    text = re.sub(caps + "[.]" + caps + "[.]" + caps + "[.]","\\1<prd>\\2<prd>\\3<prd>",text)
    text = re.sub(caps + "[.]" + caps + "[.]","\\1<prd>\\2<prd>",text)
    text = re.sub(" "+suffixes+"[.] "+starters," \\1<stop> \\2",text)
    text = re.sub(" "+suffixes+"[.]"," \\1<prd>",text)
    text = re.sub(" " + caps + "[.]"," \\1<prd>",text)
    if '?"' in text: text = text.replace('?"',"<question>")
    if '/"' in text: text = text.replace('/"',"<slash>")
    if '!"' in text: text = text.replace('!"',"<factorial>")
    text = text.replace(".",".<stop>")
    text = text.replace("?","?<stop>")
    text = text.replace("!","!<stop>")
    text = text.replace("/","/<stop>")
    text = text.replace("<prd>",".")
    text = text.replace("<question>","?")
    text = text.replace("<slash>","/")
    text = text.replace("<factorial>","!")
    sentences = text.split("<stop>")
    sentences = sentences[:-1]
    sentences = [s.strip() for s in sentences]
    return sentences

def read_files_and_save():
    path = "ml_data/aclImdb/test/neg/"
    saved_path = "ml_data/aclImdb_converted/test-neg-origin.txt"

    filenames = next(os.walk(path))[2]
    texts = []

    for name in filenames:
        with open(path + name, "r") as f:
            texts.append(f.read())

    with open(saved_path, "w") as f:
        for text in texts:
            f.write(text + "\n")
        f.close()

def trim_sentence():
    path = "ml_data/aclImdb_converted/test-pos-origin.txt"
    saved_path = "ml_data/aclImdb_converted/test-pos.txt"
    text = ""
    with open(path, "r") as f:
        text = f.read()
    # replace by the following order
    text = re.sub("<br />", " ", text)
    punctuation = '([?]|[.]|[!]|[\]|[(]|[)]|[;]|[,]|["]|[{]|[}]|[*]|[+]|[>]|[<])'
    text = re.sub(punctuation, " ", text)
    text = re.sub(" '|' ", " ", text)
    text = re.sub(" +", " ", text)
    text = text.lower()

    with open(saved_path, "w") as f:
        f.write(text)
        f.close()

def test_input():
    saved_path = "ml_data/aclImdb_converted/train-unsup.txt"
    text = ""
    with open(saved_path, "r") as f:
        text = f.read()
    print(text.count("\n"))
    if "\n" in text: 
        print("YES")
    else: 
        print("NO")