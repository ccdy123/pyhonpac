import tkinter as tk
from tkinter import ttk


class ShippingQueryGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("货运查询系统")

        # 初始化数据存储变量
        self.account = tk.StringVar()
        self.password = tk.StringVar()
        self.origin = tk.StringVar()
        self.shipping_company = tk.StringVar()

        # 创建界面元素
        self.create_widgets()

    def create_widgets(self):

        # 设置统一的内边距
        pad_options = {'padx': 5, 'pady': 5}

        # 账号
        ttk.Label(self.root, text="账号").grid(row=0, column=0, sticky=tk.W, **pad_options)
        ttk.Entry(self.root, textvariable=self.account).grid(row=0, column=1, **pad_options)

        # 密码
        ttk.Label(self.root, text="密码").grid(row=1, column=0, sticky=tk.W, **pad_options)
        ttk.Entry(self.root, textvariable=self.password, show="*").grid(row=1, column=1, **pad_options)

        # # 出发点
        # ttk.Label(self.root, text="出发点").grid(row=2, column=0, sticky=tk.W, **pad_options)
        # ttk.Entry(self.root, textvariable=self.origin).grid(row=2, column=1, **pad_options)
        #
        # # 船司
        # ttk.Label(self.root, text="船司").grid(row=3, column=0, sticky=tk.W, **pad_options)
        # ttk.Entry(self.root, textvariable=self.shipping_company).grid(row=3, column=1, **pad_options)

        # 查询
        ttk.Button(self.root, text="查询", command=self.on_query).grid(
            row=4, column=0, columnspan=2, pady=10)

        # 设置窗口居中
        self.root.eval('tk::PlaceWindow . center')

    def on_query(self):


        self.root.destroy()

    def get_inputs(self):

        return {
            "account": self.account.get(),
            "password": self.password.get(),
            # "origin": self.origin.get(),
            # "shipping_company": self.shipping_company.get()
        }

    def run(self):

        self.root.mainloop()
        return self.get_inputs()


