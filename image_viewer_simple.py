import tkinter as tk
from tkinter import filedialog, messagebox
import os
import shutil
from pathlib import Path


class ImageViewer:
    def __init__(self, root):
        self.root = root
        self.root.title("圖片瀏覽器 - Image Viewer")
        self.root.geometry("1000x700")
        self.root.configure(bg="#2b2b2b")
        
        # 變數初始化
        self.image_list = []
        self.current_index = 0
        self.current_photo = None
        self.output_folder = Path("selected_images")
        
        # 創建輸出資料夾
        self.output_folder.mkdir(exist_ok=True)
        
        # 建立 UI
        self.create_widgets()
        
    def create_widgets(self):
        # 標題區域
        title_frame = tk.Frame(self.root, bg="#1e1e1e", height=60)
        title_frame.pack(fill=tk.X, padx=10, pady=(10, 5))
        title_frame.pack_propagate(False)
        
        title_label = tk.Label(
            title_frame, 
            text="圖片瀏覽器 Image Viewer", 
            font=("Microsoft YaHei UI", 20, "bold"),
            bg="#1e1e1e",
            fg="#ffffff"
        )
        title_label.pack(pady=10)
        
        # 控制按鈕區域
        control_frame = tk.Frame(self.root, bg="#2b2b2b")
        control_frame.pack(fill=tk.X, padx=10, pady=5)
        
        # 選擇資料夾按鈕
        self.select_folder_btn = tk.Button(
            control_frame,
            text="選擇資料夾",
            command=self.select_folder,
            font=("Microsoft YaHei UI", 12, "bold"),
            bg="#4CAF50",
            fg="white",
            activebackground="#45a049",
            activeforeground="white",
            relief=tk.FLAT,
            padx=20,
            pady=10,
            cursor="hand2"
        )
        self.select_folder_btn.pack(side=tk.LEFT, padx=5)
        
        # 複製按鈕
        self.copy_btn = tk.Button(
            control_frame,
            text="複製到新資料夾",
            command=self.copy_current_image,
            font=("Microsoft YaHei UI", 12, "bold"),
            bg="#2196F3",
            fg="white",
            activebackground="#1976D2",
            activeforeground="white",
            relief=tk.FLAT,
            padx=20,
            pady=10,
            cursor="hand2",
            state=tk.DISABLED
        )
        self.copy_btn.pack(side=tk.LEFT, padx=5)
        
        # 檔案資訊標籤
        self.info_label = tk.Label(
            control_frame,
            text="請選擇資料夾載入圖片",
            font=("Microsoft YaHei UI", 11),
            bg="#2b2b2b",
            fg="#ffffff"
        )
        self.info_label.pack(side=tk.LEFT, padx=20)
        
        # 圖片顯示區域（使用 Canvas 以支援更好的縮放）
        image_container = tk.Frame(self.root, bg="#1e1e1e", relief=tk.SUNKEN, bd=2)
        image_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.canvas = tk.Canvas(
            image_container,
            bg="#1e1e1e",
            highlightthickness=0
        )
        self.canvas.pack(fill=tk.BOTH, expand=True)
        
        # 初始提示文字
        self.canvas.create_text(
            500, 250,
            text="尚未載入圖片\n\n請點擊「選擇資料夾」開始",
            font=("Microsoft YaHei UI", 14),
            fill="#888888",
            tags="placeholder"
        )
        
        # 導航按鈕區域
        nav_frame = tk.Frame(self.root, bg="#2b2b2b")
        nav_frame.pack(fill=tk.X, padx=10, pady=(5, 10))
        
        # 上一張按鈕
        self.prev_btn = tk.Button(
            nav_frame,
            text="<< 上一張",
            command=self.show_previous,
            font=("Microsoft YaHei UI", 12, "bold"),
            bg="#FF9800",
            fg="white",
            activebackground="#F57C00",
            activeforeground="white",
            relief=tk.FLAT,
            padx=30,
            pady=10,
            cursor="hand2",
            state=tk.DISABLED
        )
        self.prev_btn.pack(side=tk.LEFT, padx=5)
        
        # 下一張按鈕
        self.next_btn = tk.Button(
            nav_frame,
            text="下一張 >>",
            command=self.show_next,
            font=("Microsoft YaHei UI", 12, "bold"),
            bg="#FF9800",
            fg="white",
            activebackground="#F57C00",
            activeforeground="white",
            relief=tk.FLAT,
            padx=30,
            pady=10,
            cursor="hand2",
            state=tk.DISABLED
        )
        self.next_btn.pack(side=tk.RIGHT, padx=5)
        
        # 進度資訊
        self.progress_label = tk.Label(
            nav_frame,
            text="",
            font=("Microsoft YaHei UI", 11, "bold"),
            bg="#2b2b2b",
            fg="#4CAF50"
        )
        self.progress_label.pack(side=tk.LEFT, expand=True)
        
        # 鍵盤快捷鍵
        self.root.bind("<Left>", lambda e: self.show_previous())
        self.root.bind("<Right>", lambda e: self.show_next())
        self.root.bind("<Control-c>", lambda e: self.copy_current_image())
        
    def select_folder(self):
        """選擇資料夾並載入圖片"""
        folder_path = filedialog.askdirectory(title="選擇包含圖片的資料夾")
        
        if not folder_path:
            return
        
        # 支援的圖片格式（tkinter 原生支援）
        supported_formats = ('.png', '.gif')
        
        # 載入所有圖片檔案
        self.image_list = []
        for file in os.listdir(folder_path):
            if file.lower().endswith(supported_formats):
                self.image_list.append(os.path.join(folder_path, file))
        
        if not self.image_list:
            messagebox.showwarning(
                "警告", 
                f"所選資料夾中沒有找到支援的圖片檔案！\n\n支援格式：PNG, GIF\n\n提示：如需支援 JPG/JPEG 等格式，請安裝 Pillow 套件：\npy -m pip install Pillow"
            )
            return
        
        # 排序檔案列表
        self.image_list.sort()
        self.current_index = 0
        
        # 啟用按鈕
        self.prev_btn.config(state=tk.NORMAL)
        self.next_btn.config(state=tk.NORMAL)
        self.copy_btn.config(state=tk.NORMAL)
        
        # 顯示第一張圖片
        self.show_image()
        
        messagebox.showinfo("成功", f"已載入 {len(self.image_list)} 張圖片！")
        
    def show_image(self):
        """顯示當前圖片"""
        if not self.image_list:
            return
        
        image_path = self.image_list[self.current_index]
        
        try:
            # 清除 canvas
            self.canvas.delete("all")
            
            # 載入圖片（使用 tkinter 原生 PhotoImage）
            self.current_photo = tk.PhotoImage(file=image_path)
            
            # 獲取 canvas 尺寸
            self.canvas.update()
            canvas_width = self.canvas.winfo_width()
            canvas_height = self.canvas.winfo_height()
            
            # 獲取圖片尺寸
            img_width = self.current_photo.width()
            img_height = self.current_photo.height()
            
            # 計算縮放比例
            max_width = canvas_width - 20
            max_height = canvas_height - 20
            
            scale_w = max_width / img_width if img_width > max_width else 1
            scale_h = max_height / img_height if img_height > max_height else 1
            scale = min(scale_w, scale_h)
            
            # 如果需要縮放
            if scale < 1:
                new_width = int(img_width * scale)
                new_height = int(img_height * scale)
                self.current_photo = self.current_photo.subsample(
                    int(1/scale) if scale > 0 else 1
                )
            
            # 在 canvas 中央顯示圖片
            self.canvas.create_image(
                canvas_width // 2,
                canvas_height // 2,
                image=self.current_photo,
                anchor=tk.CENTER
            )
            
            # 更新檔案資訊
            filename = os.path.basename(image_path)
            file_size = os.path.getsize(image_path) / 1024  # KB
            self.info_label.config(
                text=f"檔名: {filename} | 大小: {file_size:.1f} KB"
            )
            
            # 更新進度資訊
            self.progress_label.config(
                text=f"第 {self.current_index + 1} 張 / 共 {len(self.image_list)} 張"
            )
            
        except Exception as e:
            messagebox.showerror("錯誤", f"無法載入圖片：{str(e)}")
    
    def show_previous(self):
        """顯示上一張圖片"""
        if not self.image_list:
            return
        
        self.current_index = (self.current_index - 1) % len(self.image_list)
        self.show_image()
    
    def show_next(self):
        """顯示下一張圖片"""
        if not self.image_list:
            return
        
        self.current_index = (self.current_index + 1) % len(self.image_list)
        self.show_image()
    
    def copy_current_image(self):
        """複製當前圖片到新資料夾"""
        if not self.image_list:
            return
        
        current_image = self.image_list[self.current_index]
        filename = os.path.basename(current_image)
        
        try:
            # 確保輸出資料夾存在（自動建立）
            self.output_folder.mkdir(parents=True, exist_ok=True)
            
            destination = self.output_folder / filename
            
            # 如果檔案已存在，添加編號
            if destination.exists():
                name, ext = os.path.splitext(filename)
                counter = 1
                while destination.exists():
                    new_filename = f"{name}_{counter}{ext}"
                    destination = self.output_folder / new_filename
                    counter += 1
            
            # 複製檔案
            shutil.copy2(current_image, destination)
            
            messagebox.showinfo(
                "成功", 
                f"圖片已複製到:\n{destination.absolute()}"
            )
            
        except Exception as e:
            messagebox.showerror("錯誤", f"複製失敗：{str(e)}")


def main():
    root = tk.Tk()
    app = ImageViewer(root)
    root.mainloop()


if __name__ == "__main__":
    main()
