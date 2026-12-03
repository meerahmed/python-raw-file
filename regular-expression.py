import re
text = "Python is fun, Learn Python today."
result = re.search(r"Python",text)
match = re.match(r"Python",text)
if match:
    print(match.group())
text2 = "Contact support at help@example.com"

match = re.search(r"\w+@\w+\.\w+",text2)
findDigit = "Order 4821: 3 items , total 1299 taka"
numbers = re.findall(r"\d+",findDigit)
if numbers:
    print(numbers)

date = "Date: 2026-11-03"
matchDate = re.search(r"(\d{4})-(\d{2})-(\d{2})", date)
if matchDate:
    all = matchDate.group(0)
    year = matchDate.group(1)
    month = matchDate.group(2)
    day = matchDate.group(2)
    print(matchDate.group())
    print("Your year,month,date is : ", year, month, day)


# Replace and Split

textReplace = "One    Two   Three"
print(re.sub(r"\s+", " ", textReplace))
textRaw = "Red, Green; Blue"
parts = re.split(r"[,;]\s",textRaw)

if parts:
    print(parts)


# print(result)
# print(match)
