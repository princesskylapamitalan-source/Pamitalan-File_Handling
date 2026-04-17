try:
    note1 = input("Enter a short note: ")

    file=open("notes.txt", "w")
    file.write(note1 + "\n")
    file.close()

    print("Note saved successfully!\n")

except Exception as e:
    print("Error while writing to file:", e)

try:
    with open("notes.txt", "r") as file:
        content = file.read()
        print("Current content of file:")
        print(content)

except FileNotFoundError:
    print("File not found. Please create the file first.")

try:
    note2 = input("\nEnter another note: ")

    with open("notes.txt", "a") as file:
        file.write(note2 + "\n")

    print("\nUpdated content:")

    with open("notes.txt", "r") as file:
        print(file.read())

except Exception as e:
    print("Error while appending to file:", e)