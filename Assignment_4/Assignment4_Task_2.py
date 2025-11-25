try:
    #Writing datas
    file=open("output.txt","a")
    str=input("Enter text to write to the file :")
    file.write(f"{str}\n")
    print("Data successfully written into output.txt.")
    file.close()

    # writing additional data using append
    file1=open("output.txt","a")
    str1=input("Enter additional ext to append :")
    file1.writelines(f"{str1}\n")
    print("Data successfully appended.")
    file1.close()

    #Reading the whole file
    file2=open("output.txt","r")
    print("Final content of output.txt:")
    lines=file2.readlines()
    for i in range(len(lines)):
        print(f"{lines[i].strip("\n")}")
except FileNotFoundError:
    print("Error : The File 'output.txt' was not found")