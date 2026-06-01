raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "
parts = raw_data.split("|")
choice = 0

while choice != 4:
    print("========== HỆ THỐNG QUẢN LÝ NHÂN SỰ ==========")
    print("1. Hiển thị chuỗi dữ liệu gốc !")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID ")
    print("4. Thoát chương trình")
    
    while True:
        choice = (input("Moi nhập chức năng : ")).strip()
        if(choice.isdigit()):
            choice = int(choice)
            if ( choice < 1 or choice > 4):
                print("Không hợp lệ, nhập lại !")
                continue 
        else:
            print("Bạn phải nhập số (1 --> 4):")
            continue
        break
    
    match choice:
        case 1: 
            print("1. Hiển thị chuỗi dữ liệu gốc !")
            print("Dữ liệu gốc raw_data : ",raw_data)
        case 2:
            print("2. Chuẩn hóa dữ liệu và in báo cáo")
            
           
            print(f"{"ID" :<20}{"Ten nhan vien" :<30}{"SDT" :<30}{"Vi tri" :<30}")
            for index in range(0,len(parts)):
                employee = parts[index].split(";")
                employee_id = employee[0].strip().upper()
                employee_name = employee[1].title().strip()
                employee[2] = employee[2].strip()
                if(employee[2].find("-") != -1):
                    employee[2] = employee[2].replace("-","")
                if(employee[2].isdigit()):
                    employee_sdt = "******" + employee[2][6:]
                else:
                    employee_sdt = "Invalid Format"
                employee_depart = employee[3].upper().strip()
                print(f"{employee_id:<20}{employee_name:<30}{employee_sdt:<30}{employee_depart:<30}")
                
                    
        case 3:
            print("3. Tìm kiếm nhân viên theo mã ID ")
            finded = 0
            find = input("Nhập ID : ").upper().strip()
            for index in range(0,len(parts)):
                employee = parts[index].split(";")
                if(find == employee[0].upper().strip()):
                    finded = 1
                    break
            if(finded == 0):
                print("ko tim thay !")
            else:
                print("Tim thay !")    
                

        case 4:
            print("THOAT")