"""
Git 使用者設定工具
設置 Git 使用者名稱和電子郵件
"""

import subprocess
import sys

# 設定輸出編碼
if sys.platform == 'win32':
    import codecs
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
    sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')


def check_git_config():
    """檢查當前 Git 設定"""
    print("=" * 70)
    print("  當前 Git 設定")
    print("=" * 70)
    
    # 檢查使用者名稱
    result = subprocess.run(
        ['git', 'config', '--global', 'user.name'],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        universal_newlines=True
    )
    
    if result.stdout.strip():
        print(f"\n✓ 使用者名稱: {result.stdout.strip()}")
        has_name = True
    else:
        print("\n✗ 尚未設置使用者名稱")
        has_name = False
    
    # 檢查電子郵件
    result = subprocess.run(
        ['git', 'config', '--global', 'user.email'],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        universal_newlines=True
    )
    
    if result.stdout.strip():
        print(f"✓ 電子郵件: {result.stdout.strip()}")
        has_email = True
    else:
        print("✗ 尚未設置電子郵件")
        has_email = False
    
    return has_name, has_email


def set_git_config():
    """設置 Git 使用者資訊"""
    print("\n" + "=" * 70)
    print("  設置 Git 使用者資訊")
    print("=" * 70)
    
    print("\n這些資訊將用於 Git 提交記錄。")
    print("建議使用您的 GitHub 使用者名稱和電子郵件。\n")
    
    # 獲取使用者名稱
    print("請輸入您的名稱（例如：Jason Hey 或 jason-hey）")
    name = input("名稱: ").strip()
    
    if not name:
        print("✗ 名稱不能為空")
        return False
    
    # 獲取電子郵件
    print("\n請輸入您的電子郵件")
    print("提示：如果您想保持隱私，可以使用 GitHub 提供的 noreply 郵件：")
    print("      username@users.noreply.github.com")
    email = input("電子郵件: ").strip()
    
    if not email:
        print("✗ 電子郵件不能為空")
        return False
    
    # 確認資訊
    print("\n" + "-" * 70)
    print("請確認以下資訊：")
    print(f"  名稱: {name}")
    print(f"  電子郵件: {email}")
    print("-" * 70)
    
    confirm = input("\n確定要設置這些資訊嗎？ (y/n): ").strip().lower()
    
    if confirm != 'y':
        print("已取消設置")
        return False
    
    # 設置使用者名稱
    try:
        subprocess.run(
            ['git', 'config', '--global', 'user.name', name],
            check=True
        )
        print(f"\n✓ 已設置使用者名稱: {name}")
    except subprocess.CalledProcessError as e:
        print(f"✗ 設置使用者名稱失敗: {e}")
        return False
    
    # 設置電子郵件
    try:
        subprocess.run(
            ['git', 'config', '--global', 'user.email', email],
            check=True
        )
        print(f"✓ 已設置電子郵件: {email}")
    except subprocess.CalledProcessError as e:
        print(f"✗ 設置電子郵件失敗: {e}")
        return False
    
    print("\n" + "=" * 70)
    print("✓ Git 使用者資訊設置完成！")
    print("=" * 70)
    
    return True


def quick_setup():
    """快速設置（使用 GitHub 使用者名稱）"""
    print("\n" + "=" * 70)
    print("  快速設置（使用 GitHub 資訊）")
    print("=" * 70)
    
    print("\n根據您的 GitHub 儲存庫 URL，您的使用者名稱似乎是：jason-hey")
    print("\n建議設定：")
    print("  名稱: jason-hey")
    print("  電子郵件: jason-hey@users.noreply.github.com")
    print("\n（使用 GitHub noreply 郵件可以保護您的隱私）")
    
    use_suggested = input("\n使用建議設定？ (y/n): ").strip().lower()
    
    if use_suggested == 'y':
        name = "jason-hey"
        email = "jason-hey@users.noreply.github.com"
        
        try:
            subprocess.run(['git', 'config', '--global', 'user.name', name], check=True)
            subprocess.run(['git', 'config', '--global', 'user.email', email], check=True)
            
            print("\n" + "=" * 70)
            print("✓ 快速設置完成！")
            print(f"  名稱: {name}")
            print(f"  電子郵件: {email}")
            print("=" * 70)
            return True
        except subprocess.CalledProcessError as e:
            print(f"✗ 設置失敗: {e}")
            return False
    else:
        return set_git_config()


def main():
    """主程式"""
    print("\n" + "=" * 70)
    print("  Git 使用者設定工具")
    print("=" * 70)
    
    # 檢查當前設定
    has_name, has_email = check_git_config()
    
    if has_name and has_email:
        print("\n✓ Git 使用者資訊已設置完成！")
        
        change = input("\n是否要修改設定？ (y/n): ").strip().lower()
        if change != 'y':
            print("保持現有設定")
            input("\n按 Enter 鍵退出...")
            return
    
    print("\n請選擇操作：")
    print("1. 快速設置（使用 GitHub 使用者名稱：jason-hey）")
    print("2. 自訂設置（手動輸入名稱和電子郵件）")
    print("0. 退出")
    
    choice = input("\n請輸入選項 (0-2): ").strip()
    
    if choice == '1':
        if quick_setup():
            print("\n現在您可以重新執行備份工具了！")
            print("執行: py fix_github_push.py")
    elif choice == '2':
        if set_git_config():
            print("\n現在您可以重新執行備份工具了！")
            print("執行: py fix_github_push.py")
    elif choice == '0':
        print("再見！")
        return
    else:
        print("無效的選項")
    
    input("\n按 Enter 鍵退出...")


if __name__ == "__main__":
    main()
