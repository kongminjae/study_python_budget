# 막혔던 부분
1. 
```Python
def csv_create(date, money_pl, money_minus):
    result = int(money_pl) - int(money_minus)
    money_list = [{'날짜': date, '수입': money_pl, '지출': money_minus, '잔액': result}]
    
    with open('money_data.csv', 'a', newline='', encoding='utf-8') as file:
        csv_writer = c.writer(file)
        
        
        csv_writer.writerows(money_list)
```

```Python
def csv_append():
        csCR.csv_create(date = st.savetime(), money_pl = "0" if (not entry01.get()) else entry01.get(), money_minus = "0" if (not entry02.get()) else entry02.get())
```

-해당 코드에서 매개변수를 변수로 넘길 때 이름이 같아야 한다는 사실을 몰라 헤메었음.
-entry01.get() is None로 조건문을 작성해서 공란 입력 시 "0"이 아닌 빈 문자열이 넘어가 오류 발생, 빈 문자열도 거짓으로 취급하는 not를 사용해 해결함.


2. 
```Python
def csv_create(date, money_pl, money_minus):
    result = int(money_pl) - int(money_minus)
    money_list = [{'날짜': date, '수입': money_pl, '지출': money_minus, '잔액': result}]
    
    with open('money_data.csv', 'a', newline='', encoding='utf-8') as file:
        csv_writer = c.writer(file)
        
        
        csv_writer.writerows(money_list)
```

-key: value 에서 value값이 들어가지 않음.

```Python
def csv_create(date, money_pl, money_minus):
    result = int(money_pl) - int(money_minus)
    money_list = [{'날짜': date, '수입': money_pl, '지출': money_minus, '잔액': result}]

    print(money_list)
    with open('money_data.csv', 'a', newline='', encoding='utf-8') as file:
        fieldnames = ['날짜', '수입', '지출', '잔액']

        csv_writer = c.DictWriter(file, fieldnames=fieldnames)

        csv_writer.writeheader()
        
        csv_writer.writerows(money_list)
```

-해당 코드로 수정하여 해결함. DictWriter 사용.


3. 
```Python
def csv_create(date, money_pl, money_minus):
    result = int(money_pl) - int(money_minus)
    money_list = [{'날짜': date, '수입': money_pl, '지출': money_minus, '잔액': result}]

    print(money_list)
    
    with open('money_data.csv', 'a', newline='', encoding='utf-8') as file:
        fieldnames = ['날짜', '수입', '지출', '잔액']

        csv_writer = c.DictWriter(file, fieldnames=fieldnames)

        
        if file.tell() == 0:
            csv_writer.writeheader()
           
        
        csv_writer.writerows(money_list)
```
-2번 코드에서 헤더가 계속 들어가는 문제가 존재했었음(리스트에 헤더:헤더 형태로 표시됨).
-조건문으로 파일이 비었을 떄만 헤더를 추가하게 함 `if file.tell() == 0` >> 마우스 커서의 위치가 0번일 때.