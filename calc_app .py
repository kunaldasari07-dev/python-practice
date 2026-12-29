import tkinter as tk
window = tk.Tk()
window.title("kunal calculator")
window.geometry("300x400")

display = tk.Entry(window, font=("Arial", 24), justify="right")
display.grid(row=0, column =0, columnspan=4,padx=10,pady=10)

def press(key):
    if key=="=":
        try:
          result = eval(display.get())
          display.delete(0,tk.END)
          display.insert(tk.END, str(result))
        except:
           display.delete(0,tk.END)
           display.insert(tk.END,"error")
    elif key=="c":
        display.delete(0,tk.END)
    else:
        display.insert(tk.END,key)
        

buttons=["7","8","9","/",
         "4","5","6","*",
         "1","2","3","-",
         "c","0","=","+"]

row = 1
col = 0
for b in buttons:
    btn = tk.Button(window, text=b, font=("Arial", 18), width=5, height=2,
                    command= lambda x=b: press(x))
    btn.grid(row=row, column=col, padx=5, pady=5)
    col = col + 1
    if col == 4:
        col = 0
        row = row + 1
window.mainloop()

