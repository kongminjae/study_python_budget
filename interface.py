import tkinter as tk
from tkinter import ttk
import save_time as st
import csv_CRUD as csCR



def make_interface():
    window = tk.Tk()
    frm = ttk.Frame(window, padding=10)
    window.title("GUI")
    # window.geometry("500x300")
    
    def print_time():
        pt = st.savetime()
        label03.config(text=pt)
    def csv_append():
        csCR.csv_create(date = st.savetime(), money_pl = "0" if (not entry01.get()) else entry01.get(), money_minus = "0" if (not entry02.get()) else entry02.get())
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

    columns = ('날짜', '수입', '지출', '잔액')

    frm.grid()

    label01 = ttk.Label(frm, text="Hello User!")
    label01.grid(column=0, row=0)

    button01 = ttk.Button(frm, text="Quit", command=window.destroy)         # tk.Tk().destroy >> 종료인듯
    button01.grid(column=2, row=0, pady=10,)

    label02 = ttk.Label(frm, text="print datetime!")
    label02.grid(column=0, row=1)

    button02 = ttk.Button(frm, text="print time!", command=print_time)
    button02.grid(column=2, row=1)

    label03 = ttk.Label(frm, text="[]")
    label03.grid(column=0, row=2, columnspan=3)

    label04 = ttk.Label(frm, text=st.rt_date())
    label04.grid(column=0, row=3)

    label05 = ttk.Label(frm, text="수입")
    label05.grid(column=0, row=4)
    entry01 = ttk.Entry(frm, width=24)
    entry01.grid(column=1,row=4)
    button03 = ttk.Button(frm, text="수입 입력", command=csv_append)
    button03.grid(column=2, row=4)
    
    label06 = ttk.Label(frm, text="지출")
    label06.grid(column=0, row=5)
    entry02 = ttk.Entry(frm, width=24)
    entry02.grid(column=1, row=5)
    button04 = ttk.Button(frm, text="지출 입력", command=csv_append)
    button04.grid(column=2, row=5)

    label07 = ttk.Label(frm, text="잔액")
    label07.grid(column=0, row=6)
    entry03 = ttk.Entry(frm, width=24)
    entry03.grid(column=1, row=6)
    button05 = ttk.Button(frm, text="잔액 출력", command=call_csv_print)
    button05.grid(column=2, row=6)

    tree01 = ttk.Treeview(frm, columns=columns, height=15, show='headings')
    for col in columns:
        tree01.heading(col, text=col)
        tree01.column(col, width=180, anchor='center' if col == '날짜' else 'e')
        tree01.grid(column=0, row=7, columnspan=3)

    window.mainloop()

if __name__ == "__main__":
    make_interface()