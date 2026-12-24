from interface import make_interface
import tkinter.messagebox as msgbox
import tkinter as tk

try:
    make_interface()

except:
    root = tk.Tk()
    root.withdraw()
    msgbox.showerror("오류!", "프로그램 오류가 발생헀습니다.")