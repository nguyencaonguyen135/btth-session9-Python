branch_names = [
    "Highlands Nhà Thờ", 
    "Highlands Bà Triệu", 
    "Highlands Nguyễn Du", 
    "Highlands Landmark 81", 
    "Highlands Trần Hưng Đạo"
]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000] 
target_achieved = [True, True, False, True, False]

while True:
    choice = input('''
===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====
1. Hiển thị báo cáo doanh thu tổng hợp
2. Thống kê chi nhánh Cao nhất / Thấp nhất
3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)
4. Thoát chương trình
================================================
Nhập lựa chọn của bạn (1-4): ''')
   
    match choice:
        case "1":
            print("\n--- BÁO CÁO DOANH THU TỔNG HỢP ---")
            print(f"{'STT':<5}|{'Tên Chi Nhánh':<25}|{'Doanh Thu (VNĐ)':<18}|{'Trạng Thái'}")
            print("-" * 60)
            
            for i, branch in enumerate(branch_names):
                status = "Đạt" if target_achieved[i] else "Không Đạt"

                print(f"{i+1:<5}|{branch:<25}|{daily_revenues[i]:<18,}|{status}")
                
            print("-" * 60)
            total_revenue = sum(daily_revenues)
            print(f"Tổng doanh thu toàn hệ thống: {total_revenue:,} VNĐ")

        case "2":
            print("\n--- THỐNG KÊ CHI NHÁNH CAO NHẤT / THẤP NHẤT ---")
            
            max_revenue = max(daily_revenues)
            min_revenue = min(daily_revenues)
            
            max_index = daily_revenues.index(max_revenue)
            min_index = daily_revenues.index(min_revenue)
            
            print(f"Chi nhánh doanh thu CAO NHẤT: {branch_names[max_index]} ({max_revenue:,} VNĐ)")
            print(f"Chi nhánh doanh thu THẤP NHẤT: {branch_names[min_index]} ({min_revenue:,} VNĐ)")

        case "3":
            print("\n--- DANH SÁCH CƠ SỞ KÉM (KHÔNG ĐẠT CHỈ TIÊU) ---")
            failed_branches = []
            
            for i, branch in enumerate(branch_names):
                if not target_achieved[i]:  
                    failed_branches.append(branch)
                    
            print(f"failed_branches = {failed_branches}")
            print(f"-> Số lượng cơ sở chưa đạt: {len(failed_branches)}")

        case "4":
            print("\nHệ thống ghi nhận dữ liệu hoàn tất. Tạm biệt!")
            break  

        case _:
            print("[Loi] Lua chon khong hop le, vui long nhap lai so tu 1 den 4!")