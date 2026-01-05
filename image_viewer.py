import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import os
import shutil
import csv
import numpy as np
import cv2
from pathlib import Path
from datetime import datetime


class ImageViewer:
    def __init__(self, root):
        self.root = root
        self.root.title("圖片瀏覽器 - Image Viewer (進階版)")
        self.root.geometry("1200x800")
        self.root.configure(bg="#2b2b2b")
        
        # 變數初始化
        self.image_list = []
        self.current_index = 0
        self.current_photo = None
        self.output_folder = Path("selected_images")
        self.original_folder = None  # 原始圖片資料夾路徑
        
        # 圖片縮放和移動相關變數
        self.original_image = None  # 原始圖片
        self.scale = 1.0  # 當前縮放比例
        self.min_scale = 0.1  # 最小縮放比例
        self.max_scale = 5.0  # 最大縮放比例
        self.offset_x = 0  # X 軸偏移
        self.offset_y = 0  # Y 軸偏移
        self.drag_start_x = 0  # 拖曳起始 X
        self.drag_start_y = 0  # 拖曳起始 Y
        self.is_dragging = False  # 是否正在拖曳
        self.has_dragged = False  # 是否有拖曳動作（用於區分點擊和拖曳）
        
        # 座標記錄相關變數
        self.csv_file = Path("coordinates.csv")  # CSV 檔案路徑
        self.mouse_x = 0  # 滑鼠 X 座標
        self.mouse_y = 0  # 滑鼠 Y 座標
        self.initialize_csv()  # 初始化 CSV 檔案
        
        # 建立 UI
        self.create_widgets()
        
    def create_widgets(self):
        # 標題區域
        title_frame = tk.Frame(self.root, bg="#1e1e1e", height=60)
        title_frame.pack(fill=tk.X, padx=10, pady=(10, 5))
        title_frame.pack_propagate(False)
        
        title_label = tk.Label(
            title_frame, 
            text="圖片瀏覽器 - 進階版", 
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
        
        # 重置縮放按鈕
        self.reset_btn = tk.Button(
            control_frame,
            text="重置縮放",
            command=self.reset_zoom,
            font=("Microsoft YaHei UI", 12, "bold"),
            bg="#9C27B0",
            fg="white",
            activebackground="#7B1FA2",
            activeforeground="white",
            relief=tk.FLAT,
            padx=20,
            pady=10,
            cursor="hand2",
            state=tk.DISABLED
        )
        self.reset_btn.pack(side=tk.LEFT, padx=5)
        
        # 設定原始圖片資料夾按鈕
        self.set_original_folder_btn = tk.Button(
            control_frame,
            text="設定原始圖片資料夾",
            command=self.set_original_folder,
            font=("Microsoft YaHei UI", 12, "bold"),
            bg="#FF5722",
            fg="white",
            activebackground="#E64A19",
            activeforeground="white",
            relief=tk.FLAT,
            padx=20,
            pady=10,
            cursor="hand2"
        )
        self.set_original_folder_btn.pack(side=tk.LEFT, padx=5)
        
        # 檔案資訊標籤
        self.info_label = tk.Label(
            control_frame,
            text="請選擇資料夾載入圖片",
            font=("Microsoft YaHei UI", 11),
            bg="#2b2b2b",
            fg="#ffffff"
        )
        self.info_label.pack(side=tk.LEFT, padx=20)
        
        # 圖片顯示區域（使用 Canvas 以支援縮放和移動）
        image_container = tk.Frame(self.root, bg="#1e1e1e", relief=tk.SUNKEN, bd=2)
        image_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.canvas = tk.Canvas(
            image_container,
            bg="#1e1e1e",
            highlightthickness=0,
            cursor="crosshair"
        )
        self.canvas.pack(fill=tk.BOTH, expand=True)
        
        # 初始提示文字
        self.canvas.create_text(
            600, 300,
            text="尚未載入圖片\n\n請點擊「選擇資料夾」開始\n\n提示：載入圖片後可使用滑鼠滾輪縮放，拖曳移動",
            font=("Microsoft YaHei UI", 14),
            fill="#888888",
            tags="placeholder"
        )
        
        # 綁定滑鼠事件
        self.canvas.bind("<MouseWheel>", self.on_mouse_wheel)  # Windows
        self.canvas.bind("<Button-4>", self.on_mouse_wheel)    # Linux 向上滾動
        self.canvas.bind("<Button-5>", self.on_mouse_wheel)    # Linux 向下滾動
        self.canvas.bind("<ButtonPress-1>", self.on_drag_start)
        self.canvas.bind("<B1-Motion>", self.on_drag_motion)
        self.canvas.bind("<ButtonRelease-1>", self.on_drag_end)
        self.canvas.bind("<Motion>", self.on_mouse_move)  # 追蹤滑鼠移動
        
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
        
        # 進度和縮放資訊
        self.progress_label = tk.Label(
            nav_frame,
            text="",
            font=("Microsoft YaHei UI", 11, "bold"),
            bg="#2b2b2b",
            fg="#4CAF50"
        )
        self.progress_label.pack(side=tk.LEFT, expand=True)
        
        # 縮放資訊
        self.zoom_label = tk.Label(
            nav_frame,
            text="",
            font=("Microsoft YaHei UI", 11, "bold"),
            bg="#2b2b2b",
            fg="#FF9800"
        )
        self.zoom_label.pack(side=tk.RIGHT, padx=20)
        
        # 座標顯示標籤
        self.coord_label = tk.Label(
            nav_frame,
            text="座標: (0, 0)",
            font=("Microsoft YaHei UI", 11, "bold"),
            bg="#2b2b2b",
            fg="#00BCD4"
        )
        self.coord_label.pack(side=tk.RIGHT, padx=20)
        
        # HSV 色彩值顯示標籤
        self.hsv_label = tk.Label(
            nav_frame,
            text="HSV: (-, -, -)",
            font=("Microsoft YaHei UI", 11, "bold"),
            bg="#2b2b2b",
            fg="#FF9800"
        )
        self.hsv_label.pack(side=tk.RIGHT, padx=20)
        
        # 鍵盤快捷鍵
        self.root.bind("<Left>", lambda e: self.show_previous())
        self.root.bind("<Right>", lambda e: self.show_next())
        self.root.bind("<Home>", lambda e: self.jump_to_first())  # Home 鍵跳到第一張
        self.root.bind("<End>", lambda e: self.jump_to_last())    # End 鍵跳到最後一張
        self.root.bind("<Return>", lambda e: self.copy_current_image())  # Enter 鍵複製圖片
        self.root.bind("<Control-c>", lambda e: self.copy_current_image())
        self.root.bind("<Control-0>", lambda e: self.reset_zoom())
        self.root.bind("<Control-plus>", lambda e: self.zoom_in())
        self.root.bind("<Control-minus>", lambda e: self.zoom_out())
    
    def initialize_csv(self):
        """初始化 CSV 檔案（如果不存在則建立表頭）"""
        if not self.csv_file.exists():
            try:
                with open(self.csv_file, 'w', newline='', encoding='utf-8-sig') as f:
                    writer = csv.writer(f)
                    writer.writerow(['檔案名稱', 'X座標', 'Y座標'])
            except Exception as e:
                messagebox.showerror("錯誤", f"無法建立 CSV 檔案：{str(e)}")
    
    def on_mouse_move(self, event):
        """追蹤滑鼠移動並更新座標顯示和 HSV 值"""
        self.mouse_x = event.x
        self.mouse_y = event.y
        self.coord_label.config(text=f"座標: ({self.mouse_x}, {self.mouse_y})")
        
        # 計算並顯示 HSV 值
        if self.original_image is not None:
            hsv_text = self.get_pixel_hsv(event.x, event.y)
            self.hsv_label.config(text=hsv_text)
        else:
            self.hsv_label.config(text="HSV: (-, -, -)")
    
    def save_coordinates(self):
        """儲存當前圖片檔名和滑鼠座標到 CSV"""
        if not self.image_list:
            messagebox.showwarning("警告", "尚未載入圖片！")
            return
        
        current_image = self.image_list[self.current_index]
        filename = os.path.basename(current_image)
        
        try:
            # 將資料寫入 CSV
            with open(self.csv_file, 'a', newline='', encoding='utf-8-sig') as f:
                writer = csv.writer(f)
                writer.writerow([filename, self.mouse_x, self.mouse_y])
            
            # 顯示成功訊息（簡短提示）
            self.info_label.config(
                text=f"✓ 已記錄: {filename} ({self.mouse_x}, {self.mouse_y})"
            )
            
            # 2秒後恢復原本的檔案資訊
            self.root.after(2000, self.restore_info_label)
            
        except Exception as e:
            messagebox.showerror("錯誤", f"無法儲存座標：{str(e)}")
    
    def restore_info_label(self):
        """恢復檔案資訊標籤的原始內容"""
        if self.image_list and self.original_image:
            image_path = self.image_list[self.current_index]
            filename = os.path.basename(image_path)
            file_size = os.path.getsize(image_path) / 1024  # KB
            img_width, img_height = self.original_image.size
            self.info_label.config(
                text=f"檔名: {filename} | 大小: {file_size:.1f} KB | 尺寸: {img_width}x{img_height}"
            )
    
    def get_pixel_hsv(self, canvas_x, canvas_y):
        """取得滑鼠位置像素的 HSV 值"""
        if self.original_image is None:
            return "HSV: (-, -, -)"
        
        try:
            # 獲取 canvas 尺寸
            self.canvas.update()
            canvas_width = self.canvas.winfo_width()
            canvas_height = self.canvas.winfo_height()
            
            # 計算初始縮放以適應視窗
            img_width, img_height = self.original_image.size
            scale_w = (canvas_width - 40) / img_width
            scale_h = (canvas_height - 40) / img_height
            initial_scale = min(scale_w, scale_h, 1.0)
            
            # 應用縮放
            final_scale = initial_scale * self.scale
            
            # 計算圖片在 canvas 中的位置（居中 + 偏移）
            center_x = canvas_width // 2 + self.offset_x
            center_y = canvas_height // 2 + self.offset_y
            
            # 計算圖片的左上角位置
            scaled_width = img_width * final_scale
            scaled_height = img_height * final_scale
            img_left = center_x - scaled_width / 2
            img_top = center_y - scaled_height / 2
            
            # 將 canvas 座標轉換為圖片座標
            img_x = (canvas_x - img_left) / final_scale
            img_y = (canvas_y - img_top) / final_scale
            
            # 檢查是否在圖片範圍內
            if img_x < 0 or img_x >= img_width or img_y < 0 or img_y >= img_height:
                return "HSV: (-, -, -)"
            
            # 轉換為整數座標
            img_x = int(img_x)
            img_y = int(img_y)
            
            # 將 PIL Image 轉換為 numpy array
            img_array = np.array(self.original_image)
            
            # 檢查圖片是否為 RGB 格式
            if len(img_array.shape) == 2:  # 灰階圖片
                return "HSV: (灰階圖片)"
            elif img_array.shape[2] == 4:  # RGBA
                # 移除 alpha 通道
                img_array = img_array[:, :, :3]
            
            # 取得該像素的 RGB 值
            pixel_rgb = img_array[img_y, img_x]
            
            # 轉換為 BGR (OpenCV 格式)
            pixel_bgr = np.array([[pixel_rgb[::-1]]], dtype=np.uint8)
            
            # 轉換為 HSV
            pixel_hsv = cv2.cvtColor(pixel_bgr, cv2.COLOR_BGR2HSV)[0][0]
            
            h, s, v = pixel_hsv
            
            return f"HSV: ({h}, {s}, {v})"
            
        except Exception as e:
            return f"HSV: (錯誤)"
        
    def select_folder(self):
        """選擇資料夾並載入圖片"""
        folder_path = filedialog.askdirectory(title="選擇包含圖片的資料夾")
        
        if not folder_path:
            return
        
        # 支援的圖片格式
        supported_formats = ('.png', '.jpg', '.jpeg', '.gif', '.bmp', '.tiff', '.webp')
        
        # 載入所有圖片檔案
        self.image_list = []
        for file in os.listdir(folder_path):
            if file.lower().endswith(supported_formats):
                self.image_list.append(os.path.join(folder_path, file))
        
        if not self.image_list:
            messagebox.showwarning("警告", "所選資料夾中沒有找到支援的圖片檔案！")
            return
        
        # 排序檔案列表
        self.image_list.sort()
        
        # 詢問使用者要從第一張還是最後一張開始
        start_choice = messagebox.askyesnocancel(
            "選擇起始位置",
            f"已載入 {len(self.image_list)} 張圖片！\n\n"
            "要從哪裡開始檢視？\n\n"
            "「是」= 從第一張開始\n"
            "「否」= 從最後一張開始\n"
            "「取消」= 從第一張開始"
        )
        
        if start_choice is False:  # 選擇「否」，從最後一張開始
            self.current_index = len(self.image_list) - 1
        else:  # 選擇「是」或「取消」，從第一張開始
            self.current_index = 0
        
        # 啟用按鈕
        self.prev_btn.config(state=tk.NORMAL)
        self.next_btn.config(state=tk.NORMAL)
        self.copy_btn.config(state=tk.NORMAL)
        self.reset_btn.config(state=tk.NORMAL)
        
        # 顯示圖片
        self.show_image()
        
    def show_image(self):
        """顯示當前圖片"""
        if not self.image_list:
            return
        
        image_path = self.image_list[self.current_index]
        
        try:
            # 載入原始圖片
            self.original_image = Image.open(image_path)
            
            # 重置縮放和偏移
            self.scale = 1.0
            self.offset_x = 0
            self.offset_y = 0
            
            # 更新顯示
            self.update_image_display()
            
            # 更新檔案資訊
            filename = os.path.basename(image_path)
            file_size = os.path.getsize(image_path) / 1024  # KB
            img_width, img_height = self.original_image.size
            self.info_label.config(
                text=f"檔名: {filename} | 大小: {file_size:.1f} KB | 尺寸: {img_width}x{img_height}"
            )
            
            # 更新進度資訊
            self.progress_label.config(
                text=f"第 {self.current_index + 1} 張 / 共 {len(self.image_list)} 張"
            )
            
        except Exception as e:
            messagebox.showerror("錯誤", f"無法載入圖片：{str(e)}")
    
    def update_image_display(self):
        """更新圖片顯示（應用縮放和偏移）"""
        if self.original_image is None:
            return
        
        # 清除 canvas
        self.canvas.delete("all")
        
        # 獲取 canvas 尺寸
        self.canvas.update()
        canvas_width = self.canvas.winfo_width()
        canvas_height = self.canvas.winfo_height()
        
        # 計算初始縮放以適應視窗
        img_width, img_height = self.original_image.size
        scale_w = (canvas_width - 40) / img_width
        scale_h = (canvas_height - 40) / img_height
        initial_scale = min(scale_w, scale_h, 1.0)  # 不放大，只縮小
        
        # 應用縮放
        final_scale = initial_scale * self.scale
        new_width = int(img_width * final_scale)
        new_height = int(img_height * final_scale)
        
        # 調整圖片大小
        resized_image = self.original_image.resize(
            (new_width, new_height),
            Image.Resampling.LANCZOS
        )
        
        # 轉換為 PhotoImage
        self.current_photo = ImageTk.PhotoImage(resized_image)
        
        # 計算圖片位置（居中 + 偏移）
        x = canvas_width // 2 + self.offset_x
        y = canvas_height // 2 + self.offset_y
        
        # 在 canvas 中顯示圖片
        self.canvas.create_image(
            x, y,
            image=self.current_photo,
            anchor=tk.CENTER,
            tags="image"
        )
        
        # 更新縮放資訊
        zoom_percent = self.scale * 100
        self.zoom_label.config(text=f"縮放: {zoom_percent:.0f}%")
    
    def on_mouse_wheel(self, event):
        """滑鼠滾輪縮放"""
        if self.original_image is None:
            return
        
        # 獲取滑鼠位置
        mouse_x = event.x
        mouse_y = event.y
        
        # 計算縮放因子
        if event.num == 5 or event.delta < 0:  # 向下滾動（縮小）
            scale_factor = 0.9
        else:  # 向上滾動（放大）
            scale_factor = 1.1
        
        # 計算新的縮放比例
        new_scale = self.scale * scale_factor
        
        # 限制縮放範圍
        if new_scale < self.min_scale:
            new_scale = self.min_scale
        elif new_scale > self.max_scale:
            new_scale = self.max_scale
        
        # 如果縮放比例沒有變化，直接返回
        if new_scale == self.scale:
            return
        
        # 計算縮放中心點相對於 canvas 中心的偏移
        canvas_width = self.canvas.winfo_width()
        canvas_height = self.canvas.winfo_height()
        center_x = canvas_width // 2
        center_y = canvas_height // 2
        
        # 調整偏移以保持滑鼠位置下的圖片點不變
        scale_ratio = new_scale / self.scale
        self.offset_x = center_x + (self.offset_x - center_x) * scale_ratio + (mouse_x - center_x) * (1 - scale_ratio)
        self.offset_y = center_y + (self.offset_y - center_y) * scale_ratio + (mouse_y - center_y) * (1 - scale_ratio)
        
        # 更新縮放比例
        self.scale = new_scale
        
        # 更新顯示
        self.update_image_display()
    
    def on_drag_start(self, event):
        """開始拖曳"""
        if self.original_image is None:
            return
        
        self.is_dragging = True
        self.has_dragged = False  # 重置拖曳標記
        self.drag_start_x = event.x
        self.drag_start_y = event.y
        self.canvas.config(cursor="fleur")  # 改變游標為移動圖示
    
    def on_drag_motion(self, event):
        """拖曳中"""
        if not self.is_dragging or self.original_image is None:
            return
        
        # 計算移動距離
        dx = event.x - self.drag_start_x
        dy = event.y - self.drag_start_y
        
        # 如果有移動，標記為拖曳狀態
        if abs(dx) > 2 or abs(dy) > 2:  # 容許 2 像素的誤差
            self.has_dragged = True
        
        # 更新偏移
        self.offset_x += dx
        self.offset_y += dy
        
        # 更新起始位置
        self.drag_start_x = event.x
        self.drag_start_y = event.y
        
        # 更新顯示
        self.update_image_display()
    
    def on_drag_end(self, event):
        """結束拖曳"""
        self.is_dragging = False
        self.canvas.config(cursor="crosshair")
        
        # 如果沒有拖曳動作，視為點擊，記錄座標
        if not self.has_dragged:
            self.save_coordinates()
    
    def reset_zoom(self):
        """重置縮放和位置"""
        if self.original_image is None:
            return
        
        self.scale = 1.0
        self.offset_x = 0
        self.offset_y = 0
        self.update_image_display()
    
    def zoom_in(self):
        """放大"""
        if self.original_image is None:
            return
        
        new_scale = self.scale * 1.2
        if new_scale <= self.max_scale:
            self.scale = new_scale
            self.update_image_display()
    
    def zoom_out(self):
        """縮小"""
        if self.original_image is None:
            return
        
        new_scale = self.scale * 0.8
        if new_scale >= self.min_scale:
            self.scale = new_scale
            self.update_image_display()
    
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
    
    def jump_to_first(self):
        """跳到第一張圖片"""
        if not self.image_list:
            return
        
        self.current_index = 0
        self.show_image()
    
    def jump_to_last(self):
        """跳到最後一張圖片"""
        if not self.image_list:
            return
        
        self.current_index = len(self.image_list) - 1
        self.show_image()
    
    def set_original_folder(self):
        """設定原始圖片資料夾"""
        folder_path = filedialog.askdirectory(title="選擇原始圖片資料夾")
        
        if folder_path:
            self.original_folder = Path(folder_path)
            messagebox.showinfo(
                "成功",
                f"已設定原始圖片資料夾:\n{self.original_folder}"
            )
    
    def find_original_image(self, result_filename):
        """根據 Result 檔名找到對應的 Original 檔案"""
        if not self.original_folder or not self.original_folder.exists():
            return None
        
        # 解析檔名格式: 20251222_171829_Webcam2_04_[Result].jpg
        # 轉換為: 20251222_171829_Webcam2_00_Original.jpg
        
        # 移除副檔名
        name_without_ext = os.path.splitext(result_filename)[0]
        ext = os.path.splitext(result_filename)[1]
        
        # 檢查是否包含 [Result]
        if "[Result]" not in name_without_ext and "[result]" not in name_without_ext.lower():
            return None
        
        # 分割檔名
        parts = name_without_ext.split('_')
        
        if len(parts) >= 4:
            # 替換倒數第二個部分為 "00"
            parts[-2] = "00"
            # 替換最後一個部分為 "Original"
            parts[-1] = "Original"
            
            # 重組檔名
            original_filename = '_'.join(parts) + ext
            original_path = self.original_folder / original_filename
            
            if original_path.exists():
                return original_path
        
        return None
    
    def copy_current_image(self):
        """複製當前圖片到新資料夾(智慧模式:如果是 Result 圖片則同時複製 Original 和 Result)"""
        if not self.image_list:
            return
        
        current_image = self.image_list[self.current_index]
        filename = os.path.basename(current_image)
        
        try:
            # 確保輸出資料夾存在(自動建立)
            self.output_folder.mkdir(parents=True, exist_ok=True)
            
            # 嘗試找到對應的 Original 圖片
            original_image_path = self.find_original_image(filename)
            
            copied_files = []  # 記錄已複製的檔案
            
            if original_image_path:
                # 找到對應的 Original 圖片,同時複製 Original 和 Result
                
                # 1. 複製 Original 圖片
                original_filename = os.path.basename(original_image_path)
                original_destination = self.output_folder / original_filename
                
                # 如果檔案已存在,添加編號
                if original_destination.exists():
                    name, ext = os.path.splitext(original_filename)
                    counter = 1
                    while original_destination.exists():
                        new_filename = f"{name}_{counter}{ext}"
                        original_destination = self.output_folder / new_filename
                        counter += 1
                
                # 複製 Original 檔案
                shutil.copy2(original_image_path, original_destination)
                copied_files.append(("Original", original_filename, original_destination))
                
                # 2. 複製當前 Result 圖片
                result_destination = self.output_folder / filename
                
                # 如果檔案已存在,添加編號
                if result_destination.exists():
                    name, ext = os.path.splitext(filename)
                    counter = 1
                    while result_destination.exists():
                        new_filename = f"{name}_{counter}{ext}"
                        result_destination = self.output_folder / new_filename
                        counter += 1
                
                # 複製 Result 檔案
                shutil.copy2(current_image, result_destination)
                copied_files.append(("Result", filename, result_destination))
                
                # 顯示成功訊息
                messagebox.showinfo(
                    "成功", 
                    f"已同時複製 Original 和 Result 圖片!\n\n"
                    f"✓ Original: {original_filename}\n"
                    f"✓ Result: {filename}\n\n"
                    f"目標資料夾:\n{self.output_folder.absolute()}"
                )
                
            else:
                # 沒有找到 Original 圖片,只複製當前圖片
                destination = self.output_folder / filename
                
                # 如果檔案已存在,添加編號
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
            messagebox.showerror("錯誤", f"複製失敗:{str(e)}")


def main():
    root = tk.Tk()
    app = ImageViewer(root)
    root.mainloop()


if __name__ == "__main__":
    main()
