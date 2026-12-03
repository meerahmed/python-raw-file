import os
print("Current working directory:", os.getcwd())

# Open a File
# file = open("python-raw-file/listOperation.txt","r",encoding="utf-8")

try:
    file = open("python-raw-file/listOperation.txt","a+",encoding="utf-8")
    #Use the file
    # newContent = "So, Please co-oparate with me."
    # file.write(newContent);
   # Move cursor to the beginning
    file.seek(0)

    # Read data from file.

    # print(file.read())        // Read single line
    # print(file.readline())    // Read by single line ata a time..
    lineCount = 0
    wordCount = 0
    for line in file:           
        lineCount += 1
        wordCount += len(line.split())

    print("Lines", lineCount)
    print("Words", wordCount)

        #Close the file
    file.close()
except FileNotFoundError:
    print("Your file is not found")
except PermissionError:
    print("You don't have permission to access the file")


