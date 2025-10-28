

## bài 1
def ngayTrongThang(thang):
    while (thang <1 or thang >12):
        thang = int (input(" nhập tháng: "))
    if thang in (1,3,5,7,8,10,12):
        return 31
    elif thang in (4,6,9,11):
        return 30
    else:
        nam = int (input(" nhập năm: "))
        if (nam % 400 ==0 or (nam% 4==0 and nam %100 != 0 )):
            return 29
        else:
           return 28 

# bài 2:
def tongLuong(sogio,luonggio):
    tong = 0
    if ( sogio>40):
        tong= sogio* luonggio+(sogio-40)*20*1.5
        return tong
    elif(sogio>0 and sogio<41):
        tong= sogio*luonggio
        return tong
    else:
        return 0
## bài 3:
def sapXepLuong(soluong):
    ds= []
    for i in range(soluong):
        luong= int(input(f'lương của nhân viên thứ {i+1}: '))
        ds.append(luong)
    for i in range (len(ds)):
        for j in range(i+1,len(ds)):
            if ds[i]> ds[j]:
               luutam= ds[i]
               ds[i] = ds[j]
               ds[j]=luutam
    return ds

## bài 4:
def xuLyTen( nhapten):
    tendu = ""
    i= 0
    while i< len(nhapten):
        if( i == 0):
            tendu += nhapten[i].capitalize()
        elif( nhapten[i-1]==" "):
            tendu += nhapten[i].capitalize()
        else:
            tendu += nhapten[i]
        i += 1
    vitricuoi= tendu.rfind(" ")
    if ( vitricuoi != -1):
        hotenlot = tendu[ :vitricuoi]
        ten = tendu[vitricuoi+1: ]
        return hotenlot, ten, tendu
        
    else:
        hotenlot = "( ko có tên và họ lót)"
        ten= tendu
        return hotenlot, ten, tendu

## bài 5:
def diemTrungBinh(soluong):
    tongheso=0
    tongdiem=0
    for i in range(soluong):
        diemmon= float(input(f' điểm môn học {i+1} :'))
        while (diemmon>10 or diemmon<0):
            print(" vui lòng nhập đúng điểm từ (0 đến 10), nhập lại")
            diemmon= float(input(f' điểm môn học {i+1} :'))
        hesomon= float(input(f"hệ số môn học {i+1} :"))
        while hesomon not in [1,1.5,2,2.5,3]:
            print(" vui lòng nhập đúng  hệ số môn, nhập lại")
            hesomon= float(input(f"hệ số môn học {i+1} :"))
        tongdiem += hesomon* diemmon
        tongheso += hesomon
    if (tongheso==0)  :
        diemtrungbinh = 0
    else:
        diemtrungbinh = tongdiem/ tongheso
    return soluong,tongheso,diemtrungbinh
