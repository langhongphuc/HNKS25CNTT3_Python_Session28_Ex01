class Employee:
    def __init__(self, id, name, salary_day, work_days, allowance, total_income, income_type):
        self.id = id
        self.name = name
        self.salary_day = salary_day
        self.work_days = work_days
        self.allowance = allowance
        self.total_income = 0
        self.income_type = ''

        self.calculate_income()
        self.classify_income()

    def calculate_income(self):
        self.total_income = self.salary_day * self.work_days + self.allowance
    
    def classify_income(self):
        if self.total_income < 9000000:
            self.income_type = 'Thấp'
        elif self.total_income < 15000000:
            self.income_type = 'Trung bình'
        elif self.total_income < 30000000:
            self.income_type = 'Khá'
        else:
            self.income_type = 'Cao'


class EmployeeManager:
    def __init__(self):
       self.employees = []

    # Hàm phụ trợ tìm id
    def find_by_id(self, id):
        for employee in self.employees:
            if employee.id == id:
                return employee
        return None

    # Hàm của case 1
    def show_employee(self):
        if self.employees == []:
            print('Danh sách nhân viên rỗng')
            return
        
        print(f'{'Mã NV':<8} | {'Họ tên':<15} | {'Lương ngày':<10} | {'Số ngày công':<15} | {'Phụ cấp':<10} | {'Tổng thu nhập':<15} | {'Loại thu nhập'}')
        
        for employee in self.employees:
            print(f'{employee.id:<8} | {employee.name:<15} | {employee.salary_day:<10} | {employee.work_days:<15} | {employee.allowance:<10} | {employee.total_income:<15} | {employee.income_type}')

    # Hàm của case 2
    def add_employee(self):
        print('--- THÊM NHÂN VIÊN ---')

        while True:
            id = input('Nhập mã NV: ').strip().upper()

            if id == '':
                print('Mã NV không được để trống')
            elif self.find_by_id(id):
                print('Mã NV đã tồn tại')
            else:
                break

        while True:
            name = input('Nhập tên nhân viên: ').strip().title()

            if name == '':
                print('Họ tên nhân viên không được để rỗng')
            else:
                break

        while True:
            salary_day = input('Nhập lương ngày: ').strip()

            if salary_day == '':
                print('Lương ngày không được để trống')

            try:
                salary_day = int(salary_day)

                if salary_day < 0:
                    print('Lương ngày phải >= 0')
                else:
                    return salary_day

            except ValueError:
                print('Lương ngày phải là số')
                break

        while True:
            work_days = input('Nhập số ngày công: ').strip()

            if work_days == '':
                print('Số ngày công không được để trống')
            
            try:
                work_days = int(work_days)

                if work_days < 0 or work_days > 31:
                    print('Ngày công phải từ 0 đến 31')
                else:
                    return work_days
                
            except ValueError:
                print('Ngày công phải là số')
                break

        while True:
            allowance = input('Nhập phụ cấp: ').strip()

            if allowance == '':
                print('Phụ cấp không được để trống')

            try:
                allowance = int(allowance)

                if allowance < 0:
                    print('Phụ cấp phải >= 0')
                else:
                    return allowance
                
            except ValueError:
                print('Phụ cấp phải là số')
                break

        employee = Employee(id, name, salary_day, work_days, allowance)
        self.employees.append(employee)
        print('Thêm nhân viên mới thành công')


    # Hàm của case 3
    def update_employee(self):
        if self.employees == []:
            print('Danh sách nhân viên rỗng')
            return

        while True:
            id = input('Nhập mã NV cần cập nhật: ').strip().upper()

            if id == '':
                print('Mã NV không được để trống')

            employee = self.find_by_id(id)

            if employee is None:
                print('Không tìm thấy nhân viên')
                break
            

        while True:
            new_salary_day = input('Nhập lương ngày mới: ').strip()

            if new_salary_day == '':
                print('Lương ngày không được để trống')

            try:
                new_salary_day = int(new_salary_day)

                if new_salary_day < 0:
                    print('Lương ngày phải >= 0')
                else:
                    return new_salary_day

            except ValueError:
                print('Lương ngày phải là số')
                break

        while True:
            new_work_days = input('Nhập số ngày công mới: ').strip()

            if new_work_days == '':
                print('Số ngày công không được để trống')
            
            try:
                new_work_days = int(new_work_days)

                if new_work_days < 0 or new_work_days > 31:
                    print('Ngày công phải từ 0 đến 31')
                else:
                    return new_work_days
                
            except ValueError:
                print('Ngày công phải là số')
                break

        while True:
            new_allowance = input('Nhập phụ cấp mới: ').strip()

            if new_allowance == '':
                print('Phụ cấp không được để trống')

            try:
                new_allowance = int(new_allowance)

                if new_allowance < 0:
                    print('Phụ cấp phải >= 0')
                else:
                    return new_allowance
                
            except ValueError:
                print('Phụ cấp phải là số')
                break

        employee.calculate_income()
        employee.classify_income()

        print('Cập nhật thành công')


    # Hàm của case 4
    def delete_employee(self):
        if self.employees == []:
            print('Danh sách nhân viên rỗng')
            return
        
        while True:
            id = input('Nhập mã nhân viên cần xóa: ').strip().upper()

            if id == '':
                print('Mã nhân viên không được để trống')
                return
            
            employee = self.find_by_id(id)

            if employee is None:
                print('Không tìm tháy mã nhân viên này')
                return
            
            confirm = input('Bạn có chắc muốn xóa nhân viên này không? (Y/N): ').strip().upper()

            if confirm == 'Y':
                self.employees.remove(employee)
                print('Xóa nhân viên thành công')
                break
            elif confirm == 'N':
                print('Đã hủy thao tác xóa')
                break
            else:
                print('Lựa chọn không hợp lệ, chỉ được chọn Y hoặc N')


    # Hàm của case 5
    def search_employee(self):
        if self.employees == []:
            print('Danh sách nhân viên rỗng')
            return
        
        keyword = input('Nhập tên nhân viên cần tìm: ').strip().lower()

        result = []

        for employee in self.employees:
            if keyword in employee.name.lower():
                result.append([employee.id, employee.name, employee.salary_day, employee.work_days, employee.allowance, employee.total_income, employee.income_type])

        if result == []:
            print('Không tìm thấy nhân viên')
            return
        else:
            print(f'{'Mã NV':<8} | {'Họ tên':<15} | {'Lương ngày':<10} | {'Số ngày công':<15} | {'Phụ cấp':<10} | {'Tổng thu nhập':<15} | {'Loại thu nhập'}')
            print(f'{employee.id:<8} | {employee.name:<15} | {employee.salary_day:<10} | {employee.work_days:<15} | {employee.allowance:<10} | {employee.total_income:<15} | {employee.income_type}')


def main(): 
    manager = EmployeeManager()
    while True:
        print('''
================ MENU ================
1. Hiển thị danh sách nhân viên
2. Thêm nhân viên mới
3. Cập nhật nhân viên
4. Xóa nhân viên
5. Tìm kiếm nhân viên
6. Thoát
=====================================''')
        choice = input('Nhập lựa chọn của bạn: ').strip()

        match choice:
            case '1':
                manager.show_employee()
            case '2':
                manager.add_employee()
            case '3':
                manager.update_employee()
            case '4':
                manager.delete_employee()
            case '5':
                manager.search_employee()
            case '6':
                print('Cảm ơn bạn đã sử dụng hệ thống quản lý nhân sự!')
                break
            case _:
                print('Lựa chọn không hợp lệ, vui lòng nhập từ 1 đến 6')

if __name__ == '__main__':
    main()