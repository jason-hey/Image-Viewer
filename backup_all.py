"""
一鍵備份工具
同時備份到 GitHub 和 Google Drive
"""

import sys
from pathlib import Path

# 導入備份模組
try:
    from backup_to_github import GitHubBackup
    from backup_to_google_drive import GoogleDriveBackup
except ImportError as e:
    print(f"錯誤: 無法導入備份模組 - {e}")
    sys.exit(1)


def print_header(title):
    """列印標題"""
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70 + "\n")


def backup_all():
    """執行完整備份（GitHub + Google Drive）"""
    print_header("🚀 一鍵備份工具 - 同時備份到 GitHub 和 Google Drive")
    
    success_count = 0
    total_count = 2
    
    # 1. GitHub 備份
    print("\n【步驟 1/2】GitHub 備份")
    print("-" * 70)
    
    github_choice = input("是否要備份到 GitHub？ (y/n): ").strip().lower()
    
    if github_choice == 'y':
        github_backup = GitHubBackup()
        
        if not github_backup.check_git_installed():
            print("\n⚠ 跳過 GitHub 備份（未安裝 Git）")
        else:
            push_choice = input("是否要推送到遠端儲存庫？ (y/n): ").strip().lower()
            
            repo_url = None
            if push_choice == 'y':
                print("\n請輸入 GitHub 儲存庫 URL")
                print("範例: https://github.com/yourusername/image-viewer.git")
                repo_url = input("URL: ").strip()
            
            commit_msg = input("提交訊息（直接按 Enter 使用預設）: ").strip() or None
            
            if github_backup.backup(repo_url, commit_msg):
                success_count += 1
                print("\n✓ GitHub 備份成功！")
            else:
                print("\n✗ GitHub 備份失敗")
    else:
        print("已跳過 GitHub 備份")
        total_count -= 1
    
    # 2. Google Drive 備份
    print("\n【步驟 2/2】Google Drive 備份")
    print("-" * 70)
    
    gdrive_choice = input("是否要備份到 Google Drive？ (y/n): ").strip().lower()
    
    if gdrive_choice == 'y':
        gdrive_backup = GoogleDriveBackup()
        
        keep_local = input("是否保留本地壓縮檔？ (y/n): ").strip().lower() == 'y'
        keep_count_input = input("保留幾個最新備份？ (預設 5): ").strip()
        keep_count = int(keep_count_input) if keep_count_input.isdigit() else 5
        
        if gdrive_backup.backup(keep_local_zip=keep_local, keep_backup_count=keep_count):
            success_count += 1
            print("\n✓ Google Drive 備份成功！")
        else:
            print("\n✗ Google Drive 備份失敗")
    else:
        print("已跳過 Google Drive 備份")
        total_count -= 1
    
    # 總結
    print_header("📊 備份完成總結")
    print(f"成功: {success_count}/{total_count}")
    
    if success_count == total_count and total_count > 0:
        print("🎉 所有備份都已成功完成！")
    elif success_count > 0:
        print("⚠ 部分備份完成")
    else:
        print("❌ 備份失敗，請檢查錯誤訊息")
    
    print("\n" + "=" * 70)


def quick_backup():
    """快速備份（使用預設設定）"""
    print_header("⚡ 快速備份模式")
    
    print("使用預設設定進行快速備份：")
    print("- GitHub: 本地提交（不推送）")
    print("- Google Drive: 自動備份，保留 5 個最新版本")
    print()
    
    confirm = input("確定要繼續？ (y/n): ").strip().lower()
    
    if confirm != 'y':
        print("已取消")
        return
    
    success_count = 0
    
    # GitHub 本地提交
    print("\n正在執行 GitHub 本地提交...")
    github_backup = GitHubBackup()
    if github_backup.check_git_installed():
        github_backup.init_git_repo()
        github_backup.create_gitignore()
        github_backup.add_and_commit()
        success_count += 1
        print("✓ GitHub 本地提交完成")
    
    # Google Drive 備份
    print("\n正在執行 Google Drive 備份...")
    gdrive_backup = GoogleDriveBackup()
    if gdrive_backup.backup(keep_local_zip=False, keep_backup_count=5):
        success_count += 1
        print("✓ Google Drive 備份完成")
    
    print_header("完成")
    print(f"成功完成 {success_count}/2 項備份任務")


def main():
    """主程式"""
    print_header("🔄 專案備份工具")
    
    print("請選擇備份模式：\n")
    print("1. 完整備份（可自訂所有選項）")
    print("2. 快速備份（使用預設設定）")
    print("3. 僅 GitHub 備份")
    print("4. 僅 Google Drive 備份")
    print("0. 退出")
    
    choice = input("\n請輸入選項 (0-4): ").strip()
    
    if choice == '1':
        backup_all()
    
    elif choice == '2':
        quick_backup()
    
    elif choice == '3':
        print_header("GitHub 備份")
        github_backup = GitHubBackup()
        
        if github_backup.check_git_installed():
            push = input("是否推送到遠端？ (y/n): ").strip().lower() == 'y'
            repo_url = None
            
            if push:
                repo_url = input("GitHub 儲存庫 URL: ").strip()
            
            commit_msg = input("提交訊息（Enter 使用預設）: ").strip() or None
            github_backup.backup(repo_url, commit_msg)
    
    elif choice == '4':
        print_header("Google Drive 備份")
        gdrive_backup = GoogleDriveBackup()
        
        keep_local = input("保留本地壓縮檔？ (y/n): ").strip().lower() == 'y'
        keep_count = int(input("保留幾個備份？ (預設 5): ").strip() or "5")
        
        gdrive_backup.backup(keep_local_zip=keep_local, keep_backup_count=keep_count)
    
    elif choice == '0':
        print("再見！")
        return
    
    else:
        print("無效的選項")
    
    input("\n按 Enter 鍵退出...")


if __name__ == "__main__":
    main()
