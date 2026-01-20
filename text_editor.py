from tkinter import *
from tkinter.filedialog import asksaveasfilename, askopenfilename

window = Tk()
window.title("MS dox")
window.geometry("600x400")
window.rowconfigure(0, weight=1, minsize=800)
window.columnconfigure(1, weight=1, minsize=800)

def open_file():
    filepath = askopenfilename(
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
    )
    if not filepath:
        return
    txt_edit.delete(1.0, END)
    with open(filepath,"r") as input_file:
        text=input_file.read()
        txt_edit.insert(END,text)
        input_file.close()
    window.title("MS dox -", filepath)

def save_file():
    filepath = asksaveasfilename(
        defaultextension="txt",
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
    )
    if not filepath:
        return
    with open(filepath, "w") as output_file:
        text=txt_edit.get(1.0, END)
        output_file.write(text)
        output_file.close()
    window.title("MS dox -", filepath)
txt_edit=Text(window)
button_fr=Frame(window,relief=RAISED,bd=5)
open_button=Button(button_fr,text="Open",command=open_file)
save_button=Button(button_fr,text="Save",command=save_file)

open_button.grid(row=0,column=0,sticky="ew",padx=5,pady=5)
save_button.grid(row=1,column=0,sticky="ew",padx=5)
button_fr.grid(row=0,column=0,sticky="nsew")
txt_edit.grid(row=0,column=1,sticky="nsew")

window.mainloop()

