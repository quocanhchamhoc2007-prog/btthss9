branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000]
target_achieved = [True, True, False, True, False] 
while True :
    print("===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====")
    print("   1. Hiển thị báo cáo doanh thu tổng hợp       ")
    print("   2. Thống kê chi nhánh Cao nhất / Thấp nhất   ")
    print("   3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)")
    print("   4. Thoát chương trình")
    print("================================================")
    choice = input("Nhập lựa chọn của bạn (1-4): _")
    match choice :
        case "1" :
            print(f"{'Tên Chi Nhánh':<30}{'Doanh Thu':<15}{'Trạng Thái':<15}")
            for i in range(len(branch_names)):
                if target_achieved[i]:
                    status = "Đạt"
                else:
                    status = "Không Đạt"
                print(f"{branch_names[i]:<30}{daily_revenues[i]:<15}{status:<15}")
        case "2" :
            max_index = daily_revenues.index(max(daily_revenues))
            min_index = daily_revenues.index(min(daily_revenues))
            print(f'''- Cơ sở co doanh thu CAO NHAT: {branch_names[max_index]} ({daily_revenues[max_index]})
            - Co so co doanh thu THAP NHAT: {branch_names[min_index]} ({daily_revenues[min_index]})''')
        case "3" :
             
             failed_branches = []

             for i in range(len(branch_names)):
                    if target_achieved[i] == False:
                        failed_branches.append(branch_names[i])

             print("\n--- DANH SÁCH CƠ SỞ KHÔNG ĐẠT CHỈ TIÊU ---")

             for branch in failed_branches:
                    print("-", branch)
        case "4" :
            print("Thoát chương trình ")
            break