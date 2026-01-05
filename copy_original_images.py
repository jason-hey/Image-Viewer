import tkinter as tk
from tkinter import filedialog, messagebox
import os
import shutil
from pathlib import Path


class OriginalImageCopier:
    def __init__(self, root):
        self.root = root
        self.root.title("複製 Original 影像工具")
        self.root.geometry("700x500")
        self.root.configure(bg="#2b2b2b")
        
        # 變數初始化
        self.source_folder = None
        self.output_folder = Path("original_images")
        
        # 建立 UI
        self.create_widgets()
        
    def create_widgets(self):
        # 標題區域
        title_frame = tk.Frame(self.root, bg="#1e1e1e", height=70)
        title_frame.pack(fill=tk.X, padx=10, pady=(10, 5))
        title_frame.pack_propagate(False)
        
        title_label = tk.Label(
            title_frame, 
            text="複製 Original 影像工具", 
            font=("Microsoft YaHei UI", 20, "bold"),
            bg="#1e1e1e",
            fg="#ffffff"
        )
        title_label.pack(pady=15)
        
        # 說明區域
        info_frame = tk.Frame(self.root, bg="#2b2b2b")
        info_frame.pack(fill=tk.X, padx=20, pady=10)
        
        info_text = tk.Label(
            info_frame,
            text="此工具會自動搜尋並複製檔名包含 Original 的所有影像檔案",
            font=("Microsoft YaHei UI", 11),
            bg="#2b2b2b",
            fg="#aaaaaa",
            justify=tk.LEFT
        )
        info_text.pack(anchor=tk.W)
        
        # 來源資料夾選擇區域
        source_frame = tk.Frame(self.root, bg="#1e1e1e", relief=tk.RIDGE, bd=2)
        source_frame.pack(fill=tk.X, padx=20, pady=10)
        
        source_label = tk.Label(
            source_frame,
            text="來源資料夾:",
            font=("Microsoft YaHei UI", 12, "bold"),
            bg="#1e1e1e",
            fg="#4CAF50"
        )
        source_label.pack(anchor=tk.W, padx=15, pady=(10, 5))
        
        self.source_path_label = tk.Label(
            source_frame,
            text="尚未選擇",
            font=("Microsoft YaHei UI", 10),
            bg="#1e1e1e",
            fg="#ffffff",
            anchor=tk.W
        )
        self.source_path_label.pack(fill=tk.X, padx=15, pady=(0, 5))
        
        select_source_btn = tk.Button(
            source_frame,
            text="選擇來源資料夾",
            command=self.select_source_folder,
            font=("Microsoft YaHei UI", 11, "bold"),
            bg="#4CAF50",
            fg="white",
            activebackground="#45a049",
            activeforeground="white",
            relief=tk.FLAT,
            padx=20,
            pady=8,
            cursor="hand2"
        )
        select_source_btn.pack(padx=15, pady=(5, 15))
        
        # 目標資料夾設定區域
        dest_frame = tk.Frame(self.root, bg="#1e1e1e", relief=tk.RIDGE, bd=2)
        dest_frame.pack(fill=tk.X, padx=20, pady=10)
        
        dest_label = tk.Label(
            dest_frame,
            text="目標資料夾:",
            font=("Microsoft YaHei UI", 12, "bold"),
            bg="#1e1e1e",
            fg="#2196F3"
        )
        dest_label.pack(anchor=tk.W, padx=15, pady=(10, 5))
        
        self.dest_path_label = tk.Label(
            dest_frame,
            text=str(self.output_folder.absolute()),
            font=("Microsoft YaHei UI", 10),
            bg="#1e1e1e",
            fg="#ffffff",
            anchor=tk.W
        )
        self.dest_path_label.pack(fill=tk.X, padx=15, pady=(0, 5))
        
        select_dest_btn = tk.Button(
            dest_frame,
            text="變更目標資料夾",
            command=self.select_dest_folder,
            font=("Microsoft YaHei UI", 11, "bold"),
            bg="#2196F3",
            fg="white",
            activebackground="#1976D2",
            activeforeground="white",
            relief=tk.FLAT,
            padx=20,
            pady=8,
            cursor="hand2"
        )
        select_dest_btn.pack(padx=15, pady=(5, 15))
        
        # 執行按鈕區域
        action_frame = tk.Frame(self.root, bg="#2b2b2b")
        action_frame.pack(fill=tk.X, padx=20, pady=20)
        
        self.copy_btn = tk.Button(
            action_frame,
            text="開始複製 Original 影像",
            command=self.copy_original_images,
            font=("Microsoft YaHei UI", 14, "bold"),
            bg="#FF9800",
            fg="white",
            activebackground="#F57C00",
            activeforeground="white",
            relief=tk.FLAT,
            padx=30,
            pady=15,
            cursor="hand2",
            state=tk.DISABLED
        )
        self.copy_btn.pack()
        
        # 狀態顯示區域
        status_frame = tk.Frame(self.root, bg="#1e1e1e", relief=tk.SUNKEN, bd=2)
        status_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(10, 20))
        
        status_title = tk.Label(
            status_frame,
            text="執行狀態:",
            font=("Microsoft YaHei UI", 11, "bold"),
            bg="#1e1e1e",
            fg="#ffffff",
            anchor=tk.W
        )
        status_title.pack(fill=tk.X, padx=10, pady=(10, 5))
        
        self.status_text = tk.Text(
            status_frame,
            font=("Consolas", 10),
            bg="#1e1e1e",
            fg="#00ff00",
            relief=tk.FLAT,
            height=8,
            wrap=tk.WORD
        )
        self.status_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))
        self.status_text.insert(tk.END, "等待執行...\n")
        self.status_text.config(state=tk.DISABLED)
        
    def select_source_folder(self):
        """選擇來源資料夾"""
        folder_path = filedialog.askdirectory(title="選擇包含影像的來源資料夾")
        
        if folder_path:
            self.source_folder = Path(folder_path)
            self.source_path_label.config(text=str(self.source_folder))
            self.copy_btn.config(state=tk.NORMAL)
            self.log_status(f"✓ 已選擇來源資料夾: {self.source_folder}\n")
            
    def select_dest_folder(self):
        """選擇目標資料夾"""
        folder_path = filedialog.askdirectory(title="選擇目標資料夾")
        
        if folder_path:
            self.output_folder = Path(folder_path)
            self.dest_path_label.config(text=str(self.output_folder))
            self.log_status(f"✓ 已變更目標資料夾: {self.output_folder}\n")
            
    def log_status(self, message):
        """記錄狀態訊息"""
        self.status_text.config(state=tk.NORMAL)
        self.status_text.insert(tk.END, message)
        self.status_text.see(tk.END)
        self.status_text.config(state=tk.DISABLED)
        self.root.update()
        
    def copy_original_images(self):
        """複製所有包含 Original 的影像檔案"""
        if not self.source_folder:
            messagebox.showwarning("警告", "請先選擇來源資料夾！")
            return
        
        # 清空狀態
        self.status_text.config(state=tk.NORMAL)
        self.status_text.delete(1.0, tk.END)
        self.status_text.config(state=tk.DISABLED)
        
        self.log_status("=" * 50 + "\n")
        self.log_status("開始搜尋並複製 Original 影像...\n")
        self.log_status("=" * 50 + "\n\n")
        
        # 支援的圖片格式
        supported_formats = ('.png', '.jpg', '.jpeg', '.gif', '.bmp', '.tiff', '.webp')
        
        try:
            # 確保目標資料夾存在
            self.output_folder.mkdir(parents=True, exist_ok=True)
            self.log_status(f"✓ 目標資料夾已準備: {self.output_folder}\n\n")
            
            # 搜尋所有包含 Original 的影像檔案
            original_images = []
            
            for file in os.listdir(self.source_folder):
                # 檢查是否為支援的影像格式
                if file.lower().endswith(supported_formats):
                    # 檢查檔名是否包含 Original (不區分大小寫)
                    if "original" in file.lower():
                        original_images.append(file)
            
            if not original_images:
                self.log_status("⚠ 未找到任何包含 Original 的影像檔案！\n")
                messagebox.showinfo("提示", "在來源資料夾中未找到任何包含 Original 的影像檔案。")
                return
            
            self.log_status(f"找到 {len(original_images)} 個包含 Original 的影像檔案\n")
            self.log_status("-" * 50 + "\n\n")
            
            # 複製檔案
            success_count = 0
            skip_count = 0
            
            for filename in original_images:
                source_path = self.source_folder / filename
                dest_path = self.output_folder / filename
                
                try:
                    # 如果目標檔案已存在，添加編號
                    if dest_path.exists():
                        name, ext = os.path.splitext(filename)
                        counter = 1
                        while dest_path.exists():
                            new_filename = f"{name}_{counter}{ext}"
                            dest_path = self.output_folder / new_filename
                            counter += 1
                        self.log_status(f"⚠ 檔案已存在，重新命名為: {dest_path.name}\n")
                    
                    # 複製檔案
                    shutil.copy2(source_path, dest_path)
                    success_count += 1
                    self.log_status(f"✓ 已複製: {filename}\n")
                    
                except Exception as e:
                    skip_count += 1
                    self.log_status(f"✗ 複製失敗: {filename} - {str(e)}\n")
            
            # 顯示結果摘要
            self.log_status("\n" + "=" * 50 + "\n")
            self.log_status("複製完成！\n")
            self.log_status("=" * 50 + "\n")
            self.log_status(f"成功: {success_count} 個檔案\n")
            if skip_count > 0:
                self.log_status(f"失敗: {skip_count} 個檔案\n")
            self.log_status(f"目標位置: {self.output_folder.absolute()}\n")
            
            messagebox.showinfo(
                "完成", 
                f"複製完成！\n\n"
                f"成功複製: {success_count} 個檔案\n"
                f"失敗: {skip_count} 個檔案\n\n"
                f"目標資料夾:\n{self.output_folder.absolute()}"
            )
            
        except Exception as e:
            self.log_status(f"\n✗ 發生錯誤: {str(e)}\n")
            messagebox.showerror("錯誤", f"執行過程中發生錯誤：\n{str(e)}")


def main():
    root = tk.Tk()
    app = OriginalImageCopier(root)
    root.mainloop()


if __name__ == "__main__":
    main()
