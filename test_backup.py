"""
備份功能測試腳本
用於測試備份腳本是否正常運作
"""

import os
import sys
from pathlib import Path

# 設定輸出編碼
if sys.platform == 'win32':
    import codecs
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
    sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')


def test_imports():
    """測試是否能正確導入備份模組"""
    print("測試 1: 檢查備份模組...")
    
    try:
        from backup_to_github import GitHubBackup
        print("  ✓ backup_to_github 模組正常")
    except ImportError as e:
        print(f"  ✗ backup_to_github 模組錯誤: {e}")
        return False
    
    try:
        from backup_to_google_drive import GoogleDriveBackup
        print("  ✓ backup_to_google_drive 模組正常")
    except ImportError as e:
        print(f"  ✗ backup_to_google_drive 模組錯誤: {e}")
        return False
    
    try:
        import backup_all
        print("  ✓ backup_all 模組正常")
    except ImportError as e:
        print(f"  ✗ backup_all 模組錯誤: {e}")
        return False
    
    return True


def test_git_installation():
    """測試 Git 是否已安裝"""
    print("\n測試 2: 檢查 Git 安裝...")
    
    import subprocess
    try:
        result = subprocess.run(
            ['git', '--version'],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            universal_newlines=True,
            check=True
        )
        print(f"  ✓ Git 已安裝: {result.stdout.strip()}")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("  ⚠ Git 未安裝（GitHub 備份功能將無法使用）")
        print("    下載: https://git-scm.com/download/win")
        return False


def test_google_drive():
    """測試 Google Drive 是否已安裝"""
    print("\n測試 3: 檢查 Google Drive...")
    
    possible_paths = [
        Path.home() / "Google Drive",
        Path.home() / "Google 雲端硬碟",
        Path.home() / "GoogleDrive",
    ]
    
    for path in possible_paths:
        if path.exists():
            print(f"  ✓ 找到 Google Drive: {path}")
            return True
    
    print("  ⚠ 未找到 Google Drive（Google Drive 備份功能將無法使用）")
    print("    下載: https://www.google.com/drive/download/")
    return False


def test_file_structure():
    """測試檔案結構是否完整"""
    print("\n測試 4: 檢查檔案結構...")
    
    required_files = [
        'backup_to_github.py',
        'backup_to_google_drive.py',
        'backup_all.py',
        '一鍵備份.bat',
        '備份功能說明.md',
    ]
    
    all_exist = True
    for file in required_files:
        if Path(file).exists():
            print(f"  ✓ {file}")
        else:
            print(f"  ✗ {file} 不存在")
            all_exist = False
    
    return all_exist


def test_backup_functionality():
    """測試備份功能（不實際執行備份）"""
    print("\n測試 5: 測試備份功能...")
    
    try:
        from backup_to_github import GitHubBackup
        github = GitHubBackup()
        print("  ✓ GitHubBackup 類別可以實例化")
    except Exception as e:
        print(f"  ✗ GitHubBackup 錯誤: {e}")
        return False
    
    try:
        from backup_to_google_drive import GoogleDriveBackup
        gdrive = GoogleDriveBackup()
        print("  ✓ GoogleDriveBackup 類別可以實例化")
    except Exception as e:
        print(f"  ✗ GoogleDriveBackup 錯誤: {e}")
        return False
    
    return True


def main():
    """主測試函數"""
    print("=" * 70)
    print("  備份功能測試")
    print("=" * 70)
    
    results = []
    
    # 執行所有測試
    results.append(("模組導入", test_imports()))
    results.append(("Git 安裝", test_git_installation()))
    results.append(("Google Drive", test_google_drive()))
    results.append(("檔案結構", test_file_structure()))
    results.append(("備份功能", test_backup_functionality()))
    
    # 顯示總結
    print("\n" + "=" * 70)
    print("  測試總結")
    print("=" * 70)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for name, result in results:
        status = "✓ 通過" if result else "✗ 失敗"
        print(f"{name:20} {status}")
    
    print(f"\n總計: {passed}/{total} 項測試通過")
    
    if passed == total:
        print("\n🎉 所有測試通過！備份功能可以正常使用。")
    elif passed >= 3:
        print("\n⚠ 部分測試通過，某些備份功能可能無法使用。")
        print("請查看上方的測試結果，並安裝缺少的軟體。")
    else:
        print("\n❌ 多項測試失敗，請檢查安裝。")
    
    print("\n" + "=" * 70)
    
    input("\n按 Enter 鍵退出...")


if __name__ == "__main__":
    main()
