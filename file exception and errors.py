try:
    with open("sample.txt", "rt") as f:
        data = f.read()
        print("Reading file content :")
        print(data)
except FileNotFoundError:
    print("Errors : The file 'sample.txt' was not found.")