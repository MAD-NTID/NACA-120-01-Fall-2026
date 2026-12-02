import re

contact_ICS = """
You may contact ICS at 585-313-1387 
or VP at 687-398-0987 or call 145 987 0123 OR
call (585)-313-1387
"""


pattern = r'\(?\d{3}\)?[-\s]?\d{3}[-\s]?\d{4}'

extracted_numbers = re.findall(pattern, contact_ICS)

print(extracted_numbers)

if extracted_numbers:
    print("We found the phone numbers:")
    print("The numbers we found are:")
    for number in extracted_numbers:
        print(number)
else:
    print("No phone number found!")