# def insert_student(name: str, math: int, eng: int):
#     total = math + eng
#     print("Name: ", name)
#     print("Total Mark: ", total)
def insert_student(name: str, math: int, eng: int):
    if type(math)==int and type(eng)==int :
        total = math + eng
        print("Name: ", name)
        print("Total Mark: ", total)
    else:
        print("Input valid type of data")




insert_student("Rifat", 10, 20)
