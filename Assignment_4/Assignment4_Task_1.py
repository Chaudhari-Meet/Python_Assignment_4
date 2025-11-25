try:
    file=open("sample.txt","r")
    print("Reading file content:")
    data=file.readlines()
    for i in range(len(data)):
        print(f"Line {i+1}:{data[i].rstrip("\n")}")
except FileNotFoundError:
    print("Error : The File 'sample.txt' was not found")