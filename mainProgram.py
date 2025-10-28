import Myfunction
from Myfunction import tinhToan
def hienMenu():
 print(" "*17+"-"*70)
 print(" "*16+"|"+" "*3+"*"*64+" "*3+"|")
 print(" "*16+"|"+3*" " + "*"*15+" Chuong Trinh Hoc Thong Minh " + "*"*20+" "*3+"|")
 print(" "*16+"|"+" "*3+"*"*64+" "*3+"|")
 print(" "*17+"-"*70)
 print(" "*8+"-"*90)
 print(" "*7+ "|"+" "*3+"="*40+"MENU"+"="*40+" "*3+"|")
 print(" "*8+"-"*90)

 print(" "*8+"-"*90)
 print(" "*7+ "|"+" "*3+"Xin vui long chon:"+" "*68+"|")
 print(" "*7+ "|"+" "*3+"1. Xem lịch"+" "*75+"|")
 print(" "*7+ "|"+" "*3+"2. Tính lương"+" "*73+"|")
 print(" "*7+ "|"+" "*3+"3. Xem lương"+" "*74+"|")
 print(" "*7+ "|"+" "*3+"4. Xem thông tin nhân viên"+" "*60+"|")
 print(" "*7+ "|"+" "*3+"5. Tính điểm của học sinh"+" "*61+"|")
 print(" "*7+ "|"+" "*3+"6. Thoát chương trình"+" "*65+"|")
 print(" "*8+"-"*90)

def menu():
  hienMenu()
  while True:
    chon= input(" Lựa chọn của bạn: ")
    if chon == "1":
        thang = int (input (" nhập tháng : "))
        kiemtra = tinhToan.ngayTrongThang(thang)
        print( f' tháng {thang} có {kiemtra} ngày') 
    elif chon == "2":
        sogio= float(input(" nhập số giờ: "))
        luonggio= float(input(" nhập lương giờ: "))
        kiemtra= tinhToan.tongLuong(sogio,luonggio)
        print(f" tổng tiền lương trong {sogio} giờ là {kiemtra}") 
    elif chon == "3":
        soluong= int(input(" nhập số lượng nhân viên: "))
        ketqua= tinhToan.sapXepLuong(soluong)  
        print(f" danh sách lương nhân viên tăng dần {ketqua} ")
    elif chon == "4":
        nhapten = input(" nhập tên : ")
        hotenlot, ten, tendu= tinhToan.xuLyTen( nhapten)
        print(f'Họ và tên lót của nhân viên là: {hotenlot}')
        print(f'Tên của nhân viên là: {ten}')    
        print(f'Họ và tên đầy đủ của nhân viên là: {tendu}')
    elif chon == "5":
        soluong= int (input("số lượng các môn học: "))
        soluong, tongheso, diemtrungbinh =tinhToan.diemTrungBinh(soluong)
        print(f" số môn học {soluong}")  
        print(f" tổng hệ số : {tongheso}")
        print(f" trung bình tổng của {soluong} môn học :{diemtrungbinh: .2f}")
    elif chon == "6":
        print("Thoát chương trình")
        break
    else:
        print("Lựa chọn không hợp lệ. Vui lòng chọn lại.")

# # Chạy chương trình
menu()


