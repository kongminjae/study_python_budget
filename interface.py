import tkinter as tk
from tkinter import ttk
import save_time as st

def make_interface():
    window = tk.Tk()
    frm = ttk.Frame(window, padding=10)
    window.title("GUI")
    # window.geometry("500x300")
    
    def print_time():
        pt = st.savetime()
        label03.config(text=pt)

    frm.grid()

    label01 = ttk.Label(frm, text="Hello User!")
    label01.grid(column=0, row=0)

    button01 = ttk.Button(frm, text="Quit", command=window.destroy)         # tk.Tk().destroy >> 종료인듯
    button01.grid(column=1, row=0, pady=10)

    label02 = ttk.Label(frm, text="print datetime!")
    label02.grid(column=0, row=1)

    button02 = ttk.Button(frm, text="print time!", command=print_time)         # tk.Tk().destroy >> 종료인듯
    button02.grid(column=1, row=1)

    label03 = ttk.Label(frm, text="[]")
    label03.grid(column=0, row=2, columnspan=2)

    label04 = ttk.Label(frm, text=st.rt_date())
    label04.grid(column=0, row=3)

    label04 = ttk.Label(frm, text="입력")
    label04.grid(column=0, row=4)
    entry01 = ttk.Entry(frm, width=16)
    entry01.grid(column=1,row=4)
    
    label04 = ttk.Label(frm, text="출력")
    label04.grid(column=0, row=5)
    entry02 = ttk.Entry(frm, width=16)
    entry02.grid(column=1, row=5)

    label04 = ttk.Label(frm, text="수정")
    label04.grid(column=0, row=6)
    entry03 = ttk.Entry(frm, width=16)
    entry03.grid(column=1, row=6)

    window.mainloop()

if __name__ == "__main__":
    make_interface()