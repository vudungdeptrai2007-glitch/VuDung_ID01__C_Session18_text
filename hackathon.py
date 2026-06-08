students_list  =  [
    {
    "student_id": "SV001", 
    "student_name " : "Vu Dung ",
    "maths" : "8.5",
    "physics" : "7.5",
    "chemistry" : "8.0",
    "AVG" : "8.0",
    "rank" : "giỏi"   
    },
    
    {
    "student_id": "SV002", 
    "student_name " :" Duc Anh " ,
    "maths" : 8.5,
    "physics" : 7.5,
    "chemistry" : 8.0,
    "AVG" : 8.0,
    "rank" : "giỏi"
        
    },
    {
    "student_id": "SV003", 
    "student_name " : "Quang Huy",
    "maths" : 8.5,
    "physics" : 7.5,
    "chemistry" : 8.0,
    "AVG" : 8.0,
    "rank" : "giỏi"  
    }
    
]

# case 1 
def display_students() :
     print("============================================DANH SÁCH SINH VIÊN=================================================================================")
     print(f"{'mã sinh viên':<10} | {'họ và tên ':<10} | {"điểm toán":<10} | {"điểm lý":<10} | {"điểm hóa":<10} | {"điểm trung bình":<10} | {"xếp loại":<10}")
     print("================================================================================================================================================")
for student in students_list : 
    print(f"{student["student_id"]:<10} | {student["student_name"]:<10} | {student["maths"]:<10} | {student["physics"]:<10} | {student["chemistry"]:<10} | {student["AVG"]:<10} | { student["rank"]:<10}")
    print("================================================================================================================================================")
        

#case 4 :
def delete_students():
    student_id = input("Nhap ma sinh vien can xoa: ")
    for students in students_list:
        if students["student_id"] == student_id :
            choice = input("Ban co chac muon xoa? (yes/no): ")
            if choice == "yes":
                students.remove(students)
                print("xóa thành công ")
            else:
                print("đã hủy xóa ")
            return
    print("Khong tim thay sinh vien.")    

while True :
    print ("""
           ==============BẢNG ĐIỂM SINH VIÊN ================
           1.hiển thị danh sách sinh viên 
           2.tiếp nhận sinh viên 
           3.cập nhật kết quả học tập 
           4.xóa sinh viên 
           5.tìm kiếm sinh viên 
           6.thống kê điểm TB 
           7.phân loại học lực 
           8.thoát chương trình  
           ==================================================
           """)
    choice = input("mời bạn nhập chức năng (1-8) : ")
    
    match choice :
        case "1" :
            display_students()
        case "4":
            delete_students()                            
        case "8" : 
            print("thoát chương trình ")
            break 
        case _:
            print("lựa chọn không hợp lệ")    
    
    
    