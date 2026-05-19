""" 
Nhap so lượng nhan vien
sau đo nhap thông tin nhân viên:
+ tên
+ số ngày đi làm
kiểm tra số ngày đi làm
+ duoi 20: hien thị can cai thiện chuyên cần
+ trên 20: nhân vien chuyên can tot

"""
while True:
    
    count = int(input('nhập số lượng nhân viên'))
    for i in range (1 , count+ 1):
        print(f'nhập thông tin nhân viên {i}')
        name = input('nhập tên nhân viên ')
        work_day = int(input('nhập số ngày đi làm '))
        if work_day >= 20:
            print('nhân viên chuyên cần tốt')
        else:
            print('cần cải thiện chuyên cần')
        print(f'thông tin nhân viên thứ {i} : tên_{name} ,  ngày làm việc {work_day} ')
    choose = input('bạn có muốn thoát hay ở lại? yes | no')
    if choose != 'yes':
        print('thoát chương trình!')
        break