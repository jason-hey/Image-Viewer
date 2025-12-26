"""
GitHub 推送問題修復工具
解決 "src refspec main does not match any" 錯誤
"""

import subprocess
import sys

# 設定輸出編碼
if sys.platform == 'win32':
    import codecs
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
    sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')


def run_git_command(cmd, description):
    """執行 Git 命令並顯示結果"""
    print(f"\n{description}...")
    try:
        result = subprocess.run(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            universal_newlines=True
        )
        
        if result.stdout:
            print(result.stdout.strip())
        if result.stderr:
            print(result.stderr.strip())
        
        return result.returncode == 0
    except Exception as e:
        print(f"錯誤: {e}")
        return False


def check_git_status():
    """檢查 Git 狀態"""
    print("=" * 70)
    print("  檢查 Git 狀態")
    print("=" * 70)
    
    # 檢查是否有提交
    result = subprocess.run(
        ['git', 'log', '--oneline', '-1'],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        universal_newlines=True
    )
    
    if result.returncode == 0:
        print(f"\n✓ 最新提交: {result.stdout.strip()}")
        has_commits = True
    else:
        print("\n✗ 尚無任何提交")
        has_commits = False
    
    # 檢查當前分支
    result = subprocess.run(
        ['git', 'branch', '--show-current'],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        universal_newlines=True
    )
    
    current_branch = result.stdout.strip()
    if current_branch:
        print(f"✓ 當前分支: {current_branch}")
    else:
        print("⚠ 沒有當前分支")
    
    # 檢查遠端儲存庫
    result = subprocess.run(
        ['git', 'remote', '-v'],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        universal_newlines=True
    )
    
    if result.stdout:
        print(f"\n遠端儲存庫:")
        print(result.stdout.strip())
    else:
        print("\n⚠ 沒有設置遠端儲存庫")
    
    return has_commits, current_branch


def fix_and_push():
    """修復並推送"""
    print("\n" + "=" * 70)
    print("  修復並推送到 GitHub")
    print("=" * 70)
    
    has_commits, current_branch = check_git_status()
    
    if not has_commits:
        print("\n需要先創建提交...")
        
        # 添加所有檔案
        if run_git_command(['git', 'add', '.'], "添加所有檔案"):
            print("✓ 檔案已添加")
        
        # 創建提交
        commit_msg = input("\n請輸入提交訊息（直接按 Enter 使用預設）: ").strip()
        if not commit_msg:
            commit_msg = "Initial commit - Image Viewer with backup features"
        
        if run_git_command(['git', 'commit', '-m', commit_msg], "創建提交"):
            print("✓ 提交已創建")
        else:
            print("✗ 創建提交失敗")
            return False
    
    # 確保分支名稱為 main
    if not current_branch or current_branch != 'main':
        print(f"\n設置分支名稱為 'main'...")
        if current_branch:
            run_git_command(['git', 'branch', '-M', 'main'], f"重命名分支 '{current_branch}' 為 'main'")
        else:
            run_git_command(['git', 'checkout', '-b', 'main'], "創建 main 分支")
    
    # 檢查遠端儲存庫
    result = subprocess.run(
        ['git', 'remote', 'get-url', 'origin'],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        universal_newlines=True
    )
    
    if result.returncode != 0:
        print("\n需要設置遠端儲存庫...")
        repo_url = input("請輸入 GitHub 儲存庫 URL: ").strip()
        
        if repo_url:
            run_git_command(['git', 'remote', 'add', 'origin', repo_url], "添加遠端儲存庫")
        else:
            print("未輸入 URL，取消操作")
            return False
    
    # 推送
    print("\n" + "=" * 70)
    print("準備推送到 GitHub...")
    print("=" * 70)
    print("\n⚠ 注意：首次推送可能需要身份驗證")
    print("\n如果使用 HTTPS URL，您需要：")
    print("1. 使用 GitHub 使用者名稱")
    print("2. 使用個人訪問令牌（PAT）作為密碼")
    print("   生成令牌: https://github.com/settings/tokens")
    print("   權限需求: repo (完整控制)")
    
    confirm = input("\n確定要推送嗎？ (y/n): ").strip().lower()
    
    if confirm == 'y':
        if run_git_command(['git', 'push', '-u', 'origin', 'main'], "推送到 GitHub"):
            print("\n" + "=" * 70)
            print("✓ 成功推送到 GitHub！")
            print("=" * 70)
            return True
        else:
            print("\n" + "=" * 70)
            print("✗ 推送失敗")
            print("=" * 70)
            print("\n常見問題解決方案：")
            print("\n1. 身份驗證失敗")
            print("   - 確保使用個人訪問令牌（PAT）而非密碼")
            print("   - 生成新令牌: https://github.com/settings/tokens")
            print("   - 勾選 'repo' 權限")
            print("\n2. 儲存庫不存在")
            print("   - 確認已在 GitHub 上創建儲存庫")
            print("   - 確認 URL 正確")
            print("\n3. 權限不足")
            print("   - 確認您有該儲存庫的寫入權限")
            return False
    else:
        print("已取消推送")
        return False


def main():
    """主程式"""
    print("\n" + "=" * 70)
    print("  GitHub 推送問題修復工具")
    print("=" * 70)
    
    print("\n此工具將幫助您解決以下錯誤：")
    print("  error: src refspec main does not match any")
    print("  error: failed to push some refs")
    
    print("\n請選擇操作：")
    print("1. 檢查 Git 狀態")
    print("2. 修復並推送到 GitHub")
    print("0. 退出")
    
    choice = input("\n請輸入選項 (0-2): ").strip()
    
    if choice == '1':
        check_git_status()
    elif choice == '2':
        fix_and_push()
    elif choice == '0':
        print("再見！")
        return
    else:
        print("無效的選項")
    
    input("\n按 Enter 鍵退出...")


if __name__ == "__main__":
    main()
