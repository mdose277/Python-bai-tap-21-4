import re
S =    input("Nhap Chuoi S: ")
word = input("Nhap tu can dem: ")
words = re.findall(r'\b\w+\b' , S.lower())
count = words.count(word.lower())
print(f"So tu '{word}' la {count}")