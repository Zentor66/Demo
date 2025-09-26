from tkinter import *
import tkinter as tk
import tkinter.ttk as ttk
from DemExam4 import view_partner
def window(info, sale):
    root = tk.Tk()
    root.title("Партнеры и скидки")
    root.geometry("910x900")
    root.iconbitmap(default="Мастер пол.ico")
    root.resizable(width=False, height=False)
    font_text = "Segoe UI"
    colors = ["#FFFFFF", "#F4E8D3", "#67BA80"]
    root.config(bg=colors[0])
    main_fraim = tk.Frame(root, width=500, height=500)
    main_fraim.pack(expand=True, fill=tk.BOTH)
    can = tk.Canvas(root, bg="white", width=910, height=100)
    can.pack(anchor="center")
    scrollbar = ttk.Scrollbar(root, orient="vertical")
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    can.configure(yscrollcommand=scrollbar.set)

    for i in range(len(info)):
        frame_1 = tk.Frame(root, bg=colors[1], borderwidth=2, width=800, height=200)
        frame_1.pack()
        type_lbl = tk.Label(frame_1, text=f"""{info[i][0]} | {info[i][1]} """, font=(font_text, 16, "bold"), bg=colors[1], fg=colors[2], width=20, anchor="w")
        type_lbl.grid(row=0, column=0, columnspan=2, sticky="w")
        sale_lbl = tk.Label(frame_1, text=f"{sale[i]}%", font=(font_text, 24, "bold"), bg=colors[1], fg=colors[2])
        sale_lbl.grid(row=0, column=2, padx=200, sticky="e")
        name_director = tk.Label(frame_1, text=info[i][2], font=(font_text, 12, "bold"), bg=colors[1], fg=colors[2])
        name_director.grid(row=1, column=0, columnspan=3, sticky="w")
        phone_num = tk.Label(frame_1, text=info[i][3], font=(font_text, 12, "bold"), bg=colors[1], fg=colors[2])
        phone_num.grid(row=2, column=0, columnspan=3, sticky="w")
        rating_lbl = tk.Label(frame_1, text=f"Рейтинг: {info[i][4]}", font=(font_text, 12, "bold"), bg=colors[1], fg=colors[2])
        rating_lbl.grid(row=3, column=0, columnspan=3, sticky="w")
        btn = tk.Button(root, text="Редактировать", font=(font_text, 12, "bold"), bg=colors[1], fg=colors[2],
                             command=lambda ind=i: view_partner(info[ind][1]))
        btn.pack(anchor="e")
    add_btn = tk.Button(root, text="Добавить", font=(font_text, 12, "bold"), bg=colors[1], fg=colors[2], command=view_partner)
    add_btn.pack()
    root.mainloop()