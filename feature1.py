patients = [
	["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
	["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]

def display_patient(patient_list):
    """
    Function: Display all patient_list in the treatment list.

    Args:
        patient_list (list): List of patient records.

    Returns:
        None
    """
    if(len(patient_list) == 0):
        print("Hiện không có bệnh nhân nào đang điều trị")

    print("--- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ ---")
    for i in range(len(patient_list)):
        print(f"{i + 1}. Mã: {patient_list[i][0]:<5} | Tên: {patient_list[i][1]:<20} | Giới tính: {patient_list[i][2]:<3} | Bệnh: {patient_list[i][3]:<20}")

display_patient(patients)
