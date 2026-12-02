import re

pattern = "RIT"

sentence1 = "RIT is an awesome university!"
sentence2 = "I dont think I want to go to RIT."

#remember match behave same as ^
#think match pattern = ^pattern
print(re.match(pattern, sentence1))
print(re.match(pattern, sentence2))

result1 = re.match(pattern, sentence1)
result2 = re.match(pattern, sentence2)

if not result1:
    print("There is no RIT at the start of sentence 1")
else:
    print("We found RIT at the start of sentence 1")


if not result2:
    print("There is no RIT at the start of sentence 2")
else:
    print("We found RIT at the start of sentence 2")

def starts_with(text, search_pattern):
    pattern=r''+ search_pattern

    result = re.match(pattern, text)
    if not result:
        return False
    return True

print(starts_with("KEMOY", "K"))
print(starts_with("KEMOY", "KE"))
print(starts_with("KEMOY", "KA"))