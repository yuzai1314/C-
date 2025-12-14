# -*- coding: utf-8 -*-
import tkinter as tk
from tkinter import messagebox

def on_yes():
    """点击任意按钮后的反应"""
    messagebox.showinfo("答应啦 ❤️", "耶！从今天起你就是我的小老婆啦～")

def main():
    root = tk.Tk()
    root.title("小小表白机")
    root.geometry("480x360")       # 窗口大小
    root.resizable(False, False)   # 不允许拉伸
    root.configure(bg="#ffd6e7")   # 整体粉粉的背景

    # 中间白色卡片区域
    card = tk.Frame(
        root,
        bg="white",
        highlightbackground="#ff99c2",  # 边框颜色
        highlightthickness=2
    )
    card.pack(expand=True, padx=30, pady=30, fill="both")

    # 上方标题文字
    title_label = tk.Label(
        card,
        text="愿意做我老婆吗？",
        bg="white",
        fg="#ff4d88",
        font=("Microsoft YaHei", 22, "bold")  # 没有这个字体可以换成 SimHei 等
    )
    title_label.pack(pady=(25, 5))

    # 中间爱心
    heart_label = tk.Label(
        card,
        text="❤",
        bg="white",
        fg="#ff3366",
        font=("Microsoft YaHei", 80, "bold")
    )
    heart_label.pack(pady=5)

    # 小提示文字（可不要）
    tip_label = tk.Label(
        card,
        text="（温馨提示：这里只有同意和必须同意两种选择哦～）",
        bg="white",
        fg="#ff7aa2",
        font=("Microsoft YaHei", 10)
    )
    tip_label.pack(pady=(0, 10))

    # 按钮区域
    btn_frame = tk.Frame(card, bg="white")
    btn_frame.pack(pady=(10, 25))

    # 通用按钮样式
    btn_style = {
        "bg": "#ff85a2",
        "activebackground": "#ff5c8a",
        "fg": "white",
        "activeforeground": "white",
        "font": ("Microsoft YaHei", 14, "bold"),
        "width": 10,
        "relief": "flat",
        "bd": 0,
        "cursor": "hand2",
        "command": on_yes
    }

    # 左边按钮：同意
    btn_yes = tk.Button(btn_frame, text="同意", **btn_style)
    btn_yes.grid(row=0, column=0, padx=15)

    # 右边按钮：必须同意
    btn_must_yes = tk.Button(btn_frame, text="必须同意", **btn_style)
    btn_must_yes.grid(row=0, column=1, padx=15)

    root.mainloop()

if __name__ == "__main__":
    main()
