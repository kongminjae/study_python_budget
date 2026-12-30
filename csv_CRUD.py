import csv as c
import save_time as st
import balance as blc

def csv_create(date, money_pl, money_minus):            
    
    
    with open('money_data.csv', 'a', newline='', encoding='utf-8-sig') as file:
        if file.tell() == 0:
            result = int(money_pl) - int(money_minus)
        else:
            result = blc.csv_balance() + int(money_pl) - int(money_minus)
            
        money_list = [{'날짜': date, '수입': money_pl, '지출': money_minus, '잔액': result}]
        fieldnames = ['날짜', '수입', '지출', '잔액']

        csv_writer = c.DictWriter(file, fieldnames=fieldnames)          # 딕셔너리를 csv로 만듦(fieldnames이 key값)

        
        if file.tell() == 0:
            csv_writer.writeheader()                                    # key값이 될 header를 작성(파일 내부의 포인터(커서)가 0번째에 있을 때(비어있을 때))
           
        
        csv_writer.writerows(money_list)

def csv_print():
    money_list = []
    with open('money_data.csv', 'r', encoding='utf-8-sig') as file:
        csv_reader = c.DictReader(file)

        for row in csv_reader:
            money_value = {
            '날짜': row['날짜'],
            '수입': row['수입'],
            '지출': row['지출'],
            '잔액': row['잔액']
        }
            money_list.append(money_value)          # csv를 딕셔너리 리스트 형태로 만듦

    return money_list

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

    return new_list
if __name__ == "__main__":
    csv_create(date = st.savetime, money_pl = 0, money_minus = 0)