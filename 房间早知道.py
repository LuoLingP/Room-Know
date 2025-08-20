import json
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import webbrowser

def tiqv_gui():
    def parse_json():
        json_str = text_input.get("1.0", tk.END).strip()
        if not json_str:
            messagebox.showwarning("输入为空", "请输入数据！")
            return

        try:
            data = json.loads(json_str)
            if not isinstance(data, list) or len(data) == 0:
                raise ValueError("数据应为非空数组")

            student = data[0]
            room_code = student.get("roomCode", "").strip()

            if room_code and len(room_code) >= 6:
                building_number = room_code[4:6]
                room_number = room_code[-3:]
                result = f"楼号：{building_number}\n房间号：{room_number}"
                result_label.config(text=result, foreground="black")
            else:
                result_label.config(text="您的寝室尚未分配", foreground="red")

        except json.JSONDecodeError:
            result_label.config(text="错误：格式不正确！", foreground="red")
            messagebox.showerror("解析错误", "请检查输入格式！\n详细错误：无效的JSON")
        except (ValueError, KeyError, IndexError):
            result_label.config(text="错误：数据格式不正确！", foreground="red")
            messagebox.showerror("数据格式错误", "请确保输入数据无误！")
        except Exception as e:
            result_label.config(text=f"未知错误：{e}", foreground="red")
            messagebox.showerror("错误", f"发生未知错误：{e}")

    root = tk.Tk()
    root.title("武大寝室信息获取")
    root.geometry("800x500")
    root.resizable(True, True)

    ttk.Label(root, text="寝室信息提取", font=("微软雅黑", 16, "bold")).pack(pady=10)

    hint_frame = ttk.Frame(root)
    hint_frame.pack(pady=5)

    ttk.Label(hint_frame, text="单击右侧网页已打开网页，若未登录则通过统一身份认证登录：", font=("微软雅黑", 10)).pack(side=tk.LEFT)

    url = "http://ihome.whu.edu.cn/gy-mobile/query/get_self_info_json"
    ttk.Button(hint_frame, text=url, command=lambda: webbrowser.open_new(url), cursor="hand2").pack(side=tk.LEFT)

    ttk.Label(root, text="复制网页全文并粘贴到下方：", font=("微软雅黑", 10)).pack(pady=5)

    text_input = scrolledtext.ScrolledText(root, height=15, width=70, wrap=tk.WORD)
    text_input.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)

    result_frame = ttk.LabelFrame(root, text="结果", padding=10)
    result_frame.pack(padx=20, pady=10, fill=tk.X)

    result_label = ttk.Label(result_frame, text="尚未解析", font=("微软雅黑", 10), foreground="gray", justify="left", anchor="w")
    result_label.pack(fill=tk.X)

    ttk.Button(root, text="解析", command=parse_json).pack(pady=10)

    root.mainloop()

if __name__ == "__main__":
    tiqv_gui()