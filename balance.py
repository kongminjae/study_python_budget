import csv as c

def csv_balance():
    with open('money_data.csv', 'r', encoding='utf-8-sig') as file:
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
if __name__ == "__main__":
    csv_balance()