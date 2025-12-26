"""
Google Drive 自動備份腳本
自動將專案備份到 Google 雲端硬碟
"""

import os
import shutil
import zipfile
from datetime import datetime
from pathlib import Path


class GoogleDriveBackup:
    def __init__(self, project_path=None):
        self.project_path = project_path or Path(__file__).parent
        self.backup_folder_name = "ImageViewer_Backups"
        
    def find_google_drive_path(self):
        """尋找 Google Drive 路徑"""
        possible_paths = [
            Path.home() / "Google Drive",
            Path.home() / "Google 雲端硬碟",
            Path.home() / "GoogleDrive",
            Path("C:/Users") / os.getenv('USERNAME') / "Google Drive",
            Path("C:/Users") / os.getenv('USERNAME') / "Google 雲端硬碟",
        ]
        
        for path in possible_paths:
            if path.exists():
                print(f"✓ 找到 Google Drive: {path}")
                return path
        
        print("✗ 未找到 Google Drive 資料夾")
        print("\n可能的原因：")
        print("1. 尚未安裝 Google Drive 桌面版")
        print("2. Google Drive 安裝在非預設位置")
        return None
    
    def create_backup_folder(self, google_drive_path):
        """在 Google Drive 中創建備份資料夾"""
        backup_path = google_drive_path / self.backup_folder_name
        backup_path.mkdir(exist_ok=True)
        print(f"✓ 備份資料夾: {backup_path}")
        return backup_path
    
    def create_zip_backup(self):
        """創建專案的 ZIP 壓縮檔"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        zip_filename = f"ImageViewer_Backup_{timestamp}.zip"
        zip_path = self.project_path / zip_filename
        
        print(f"\n正在創建壓縮檔: {zip_filename}")
        
        # 要排除的檔案和資料夾
        exclude_patterns = {
            '__pycache__',
            '.git',
            '.vscode',
            '.idea',
            'selected_images',  # 不備份輸出資料夾
            '*.pyc',
            '*.pyo',
            '*.zip',
        }
        
        with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for root, dirs, files in os.walk(self.project_path):
                # 排除特定資料夾
                dirs[:] = [d for d in dirs if d not in exclude_patterns]
                
                for file in files:
                    # 排除特定檔案
                    if any(file.endswith(ext.replace('*', '')) for ext in exclude_patterns if '*' in ext):
                        continue
                    if file == zip_filename:  # 不要包含自己
                        continue
                    
                    file_path = Path(root) / file
                    arcname = file_path.relative_to(self.project_path)
                    zipf.write(file_path, arcname)
                    print(f"  + {arcname}")
        
        print(f"✓ 壓縮檔已創建: {zip_path}")
        return zip_path
    
    def copy_to_google_drive(self, zip_path, backup_path):
        """複製壓縮檔到 Google Drive"""
        destination = backup_path / zip_path.name
        
        print(f"\n正在複製到 Google Drive...")
        shutil.copy2(zip_path, destination)
        print(f"✓ 已複製到: {destination}")
        
        return destination
    
    def cleanup_old_backups(self, backup_path, keep_count=5):
        """清理舊的備份檔案，只保留最新的幾個"""
        backup_files = sorted(
            backup_path.glob("ImageViewer_Backup_*.zip"),
            key=lambda x: x.stat().st_mtime,
            reverse=True
        )
        
        if len(backup_files) > keep_count:
            print(f"\n清理舊備份（保留最新 {keep_count} 個）...")
            for old_backup in backup_files[keep_count:]:
                print(f"  - 刪除: {old_backup.name}")
                old_backup.unlink()
            print(f"✓ 已清理 {len(backup_files) - keep_count} 個舊備份")
    
    def cleanup_local_zip(self, zip_path):
        """刪除本地臨時壓縮檔"""
        if zip_path.exists():
            zip_path.unlink()
            print(f"✓ 已刪除本地臨時檔案")
    
    def backup(self, keep_local_zip=False, keep_backup_count=5):
        """執行完整備份流程"""
        print("=" * 60)
        print("Google Drive 自動備份工具")
        print("=" * 60)
        
        # 尋找 Google Drive
        google_drive_path = self.find_google_drive_path()
        if not google_drive_path:
            print("\n⚠ 無法執行備份")
            print("\n解決方案：")
            print("1. 安裝 Google Drive 桌面版")
            print("   下載: https://www.google.com/drive/download/")
            print("2. 或手動指定 Google Drive 路徑")
            return False
        
        # 創建備份資料夾
        backup_path = self.create_backup_folder(google_drive_path)
        
        # 創建 ZIP 壓縮檔
        zip_path = self.create_zip_backup()
        
        # 複製到 Google Drive
        destination = self.copy_to_google_drive(zip_path, backup_path)
        
        # 清理舊備份
        self.cleanup_old_backups(backup_path, keep_backup_count)
        
        # 清理本地臨時檔案
        if not keep_local_zip:
            self.cleanup_local_zip(zip_path)
        
        print("\n" + "=" * 60)
        print("✓ 備份完成！")
        print(f"備份位置: {destination}")
        print("=" * 60)
        
        return True


def manual_backup_to_folder():
    """手動選擇備份位置"""
    print("\n手動備份模式")
    print("-" * 60)
    
    backup = GoogleDriveBackup()
    
    # 讓使用者輸入自訂路徑
    print("\n請輸入備份目標資料夾的完整路徑")
    print("（例如: D:\\Backups 或直接按 Enter 使用預設路徑）")
    
    custom_path = input("\n目標路徑: ").strip()
    
    if custom_path:
        target_path = Path(custom_path)
        if not target_path.exists():
            create = input(f"\n資料夾不存在，是否創建？ (y/n): ").strip().lower()
            if create == 'y':
                target_path.mkdir(parents=True, exist_ok=True)
            else:
                print("已取消備份")
                return
    else:
        # 使用專案目錄下的 backups 資料夾
        target_path = backup.project_path / "backups"
        target_path.mkdir(exist_ok=True)
    
    print(f"\n備份目標: {target_path}")
    
    # 創建壓縮檔
    zip_path = backup.create_zip_backup()
    
    # 複製到目標位置
    destination = target_path / zip_path.name
    shutil.copy2(zip_path, destination)
    print(f"\n✓ 已備份到: {destination}")
    
    # 清理本地臨時檔案
    if target_path != backup.project_path:
        backup.cleanup_local_zip(zip_path)
    
    print("\n備份完成！")


def main():
    """主程式"""
    print("\n歡迎使用 Google Drive 自動備份工具！\n")
    
    print("請選擇備份方式：")
    print("1. 自動備份到 Google Drive")
    print("2. 手動選擇備份位置")
    
    choice = input("\n請輸入選項 (1 或 2): ").strip()
    
    if choice == '1':
        backup = GoogleDriveBackup()
        
        # 詢問保留設定
        keep_local = input("\n是否保留本地壓縮檔？ (y/n，預設 n): ").strip().lower() == 'y'
        
        keep_count_input = input("保留幾個最新備份？ (預設 5): ").strip()
        keep_count = int(keep_count_input) if keep_count_input.isdigit() else 5
        
        # 執行備份
        backup.backup(keep_local_zip=keep_local, keep_backup_count=keep_count)
    
    elif choice == '2':
        manual_backup_to_folder()
    
    else:
        print("無效的選項")
    
    input("\n按 Enter 鍵退出...")


if __name__ == "__main__":
    main()
