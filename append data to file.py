data =  input("Enter text to write to the file: ")
with open("output.txt", "w") as f:
    f.write(data + "\n")
    print("Data successfully written to output.txt")
data_1 =  input("\nEnter additional text to append: ")
with open("output.txt", "a") as f:
    f.write(data_1 + "\n")
print("Data successfully appended")
print("\nFinal content of output.txt:")
with open("output.txt", "r") as f:
    content = f.read()
    print(content)