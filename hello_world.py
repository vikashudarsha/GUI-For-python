import tkinter as tk

#create a window
root = tk.Tk()
width, height = 400,400

display_width = root.winfo_screenwidth()
display_height = root.winfo_screenheight()

left = int(display_width/2 - width/2)
top  =  int(display_height/2 - height/2)

root.geometry(f'{width}x{height}+{left}+{top}') #widthxheight+left+top



root.title("Hello World")

root.resizable(False, False)#True can resize /False Cant

root.iconbitmap('icon.ico')

# run the window
root.mainloop()

print("Main loop eka run avasthavedi close kaloth thmi me line ekt enne...")