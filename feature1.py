patients = [
	["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
	["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]

def display_patient(patients):
    if(len(patients) == 0):
        print("Hiện không có bệnh nhân nào đang điều trị")
    print("--- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ ---")
    for i in range(len(patients)):
        print(f"{i + 1}. Mã: {patients[i][0]:<5} | Tên: {patients[i][1]:<20} | Giới tính: {patients[i][2]:<3} | Bệnh: {patients[i][3]:<20}")

display_patient(patients)
