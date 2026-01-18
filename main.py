from customtkinter import *
window = CTk()
window.geometry("400x400")

text = CTkTextbox(window, width=380, height=280)
text.pack(pady=10)

text_entry = CTkEntry(window, width=380)
text_entry.pack(pady=10)

btn = CTkButton(window, text='Клік', width=380)
btn.pack()

window.title("Task2")
window.configure(fg_color="blue")
window.mainloop()
