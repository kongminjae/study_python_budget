import csv as c
import save_time as st
import balance as blc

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

def csv_print():
    money_list = []
    with open('money_data.csv', 'r', encoding='utf-8') as file:
        csv_reader = c.DictReader(file)

        for row in csv_reader:
            money_value = {
            '날짜': row['날짜'],
            '수입': row['수입'],
            '지출': row['지출'],
            '잔액': row['잔액']
        }
            money_list.append(money_value)

    return money_list
if __name__ == "__main__":
    csv_create(date = st.savetime, money_pl = 0, money_minus = 0)