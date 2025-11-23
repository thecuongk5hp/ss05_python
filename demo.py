# Cac thao tac lam viec voi file (read, write ,exit)
# Thao tac doc file
file_path = "document.txt"
file = open(file_path, "r", encoding="utf-8")
content = file.read()

print(f"{content}")

# ket thuc doc 
file.close()

# Thao tac ghi file
try:
    with open("README.md", "w", encoding="utf-8") as create_file:
        create_file.write("# TIeu de 1\n")
        create_file.write("## TIeu de 2\n")
        create_file.write("### TIeu de 3\n")
except FileNotFoundError:
    print("Khong tim thay file")
except IOError:
    print("Da co loi xay ra")
                   
# Dong file
images_file = open("images/avatar.png", "w", encoding="utf-8")