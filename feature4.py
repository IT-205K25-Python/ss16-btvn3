patients = [
	["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
	["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]



def search_by_disease(patient_list):
    """
    Function: Search and count patients by disease keyword.

    Args:
        patient_list (list): List of patient records.

    Returns:
        None
    """
    key_word = input("Nhập từ khóa tên bệnh: ")
    count = 0
    print("Kết quả tìm kiếm:")
    for i in range(len(patient_list)):
        if(key_word.lower() in patient_list[i][3].lower()):   
            print(f"{count + 1}. Mã: {patient_list[i][0]:<5} | Tên: {patient_list[i][1]:<20} | Giới tính: {patient_list[i][2]:<3} | Bệnh: {patient_list[i][3]:<20}")
            count += 1

    if(count == 0):
        print("Không tìm thấy bệnh nhân nào phù hợp.")
    else:
        print(f"Có tổng cộng {count} bệnh nhân mắc bệnh liên quan đến '{key_word}'.")


search_by_disease(patients)
