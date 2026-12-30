# 막혔던 부분 || 어려웠던 부분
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


4. 
```Python
tree01 = ttk.Treeview(frm, columns=columns, height=15, show='headings')
    for col in columns:
        tree01.heading(col, text=col)
        tree01.column(col, width=180, anchor='center' if col == '날짜' else 'e')
        tree01.grid(column=0, row=7, columnspan=3)
```

```Python
def call_csv_print():
        cp = csCR.csv_print()
        tree01.delete(*tree01.get_children())
        for row in cp:
            tree01.insert('', tk.END, values=(
            row['날짜'],
            f"{int(row['수입']):,}",
            f"{int(row['지출']):,}",
            f"{int(row['잔액']):,}",
        ))
```

- Text를 Treeview로 바꾸고 코드 수정, delete 방식과 insert 방식이 달라 헤멨음


5. 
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

- 기존 코드로 추가시 별도의 잔액 합산이 없어 추가된 행의 잔액만 표시함


```Python
def csv_create(date, money_pl, money_minus):
    
    
    with open('money_data.csv', 'a', newline='', encoding='utf-8') as file:
        if file.tell() == 0:
            result = int(money_pl) - int(money_minus)
        else:
            result = blc.csv_balance() + int(money_pl) - int(money_minus)
            
        money_list = [{'날짜': date, '수입': money_pl, '지출': money_minus, '잔액': result}]
        fieldnames = ['날짜', '수입', '지출', '잔액']

        csv_writer = c.DictWriter(file, fieldnames=fieldnames)

        
        if file.tell() == 0:
            csv_writer.writeheader()
           
        
        csv_writer.writerows(money_list)
```

```Python
def csv_balance():
    with open('money_data.csv', 'r', encoding='utf-8') as file:
        csv_reader = c.DictReader(file)

        for row in csv_reader:
            money_value = {
            '날짜': row['날짜'],
            '수입': row['수입'],
            '지출': row['지출'],
            '잔액': row['잔액']
        }
            
            sum_balance = int(money_value['잔액'])

    
    return sum_balance
```

- balance.py 모듈 추가, 마지막 잔액을 가져와 수입/지출과 계산하여 잔액을 계산함

```csv
날짜,수입,지출,잔액
[26-12-29 | 12:45:01 | 378853],11,1,10
[26-12-29 | 12:45:06 | 931763],2,1,11
[26-12-29 | 12:52:38 | 140480],3,1,13
[26-12-29 | 12:52:54 | 720524],3,0,16
[26-12-29 | 12:55:07 | 200918],0,1,15
[26-12-29 | 12:55:15 | 066669],22,2,35

```

6. 
```Python
def csv_save(full_list):             
    new_list = []
    current_balance = 0
    for i in full_list:
        temp_dict = {}
        for k, v in i.items():
            temp_dict[k] = v
        plus = int(temp_dict.get("수입") or 0)
        minus = int(temp_dict.get("지출") or 0)
        current_balance += plus - minus

        temp_dict["잔액"] = current_balance
        new_list.append(temp_dict)

    # "w" 모드로 열어서 기존 CSV에 덮어쓰기
    with open('money_data.csv', mode="w", encoding="utf-8-sig", newline="") as f:
        fieldnames = ['날짜', '수입', '지출', '잔액']
        writer = c.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()      # 첫 줄에 헤더(컬럼명) 쓰기
        writer.writerows(new_list) # 딕셔너리 리스트 전체 한 번에 쓰기
```

- utf-8-sig썼다가 KeyError나서 헤멤(전부 다 utf-8-sig로 변경)

```Python
def tree_del():
        temp_del = []
        response = tk.messagebox.askyesno("삭제하시겠습니까?", "선택된 내역을 삭제하시겠습니까? (삭제 시 예(Y) 선택)")
        if response:
            selected = tree01.selection()
            print(selected)
            for i in selected:
                print(tree01.index(i))
                temp_del.append(tree01.index(i))
            full_list = csCR.csv_print()
            for i in range(len(temp_del) -1, -1, -1):
                del full_list[temp_del[i]]
                csCR.csv_save(full_list)
            tk.messagebox.showinfo("삭제", "삭제되었습니다.")
        else:
            tk.messagebox.showinfo("취소", "취소되었습니다.")
```

- 삭제기능 추가, 뒤쪽 인덱스에서부터 삭제하지 않아 삭제가 제대로 안 됐었으나 해결