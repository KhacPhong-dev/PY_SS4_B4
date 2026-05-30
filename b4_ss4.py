is_suscess = True
count = 0

while is_suscess:
    choice = int(input(f"Lượt đoán {count +1} - Nhập số của bạn :"))
    
    if choice != 79:
        count +=1
        if choice >79:
            print("Số của bạn lớn hơn số may mắn")
        elif choice <79:
            print("Số của bạn nhỏ hơn số may mắn ")
        
        if count >=5:
            print("bạn đã nhập quá số lần đoán ")
            is_suscess = False
    else:
        print("Chúc mừng!Bạn đã đoán chính xác")
        is_suscess =  False

