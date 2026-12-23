import datetime as dt

def savetime():
    today = dt.datetime.today()
    # print(today)
    ymd = today.strftime("%y-%m-%d")
    hms = today.strftime("%H:%M:%S")
    ms = today.strftime("%f")
    return f"[{ymd} | {hms} | {ms}]"
    # print(ymd, hms)

def rt_date():
    today = dt.datetime.today()
    ymd = today.strftime("%y-%m-%d")
    return f"날짜: {ymd}"
if __name__ == "__main__":
    savetime()