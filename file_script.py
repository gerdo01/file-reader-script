file = None

try:
    file = open("secure.txt", "r")
    content = file.read()
    print(content)

except FileNotFoundError:
    print("Error: File not found")

except Exception as e:
    print("An error occurred:", e)

finally:
    if file:
        file.close()
        print("File closed safely")
