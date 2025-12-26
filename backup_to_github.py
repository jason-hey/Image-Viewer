"""
GitHub 自動備份腳本
自動將專案上傳到 GitHub 儲存庫
"""

import subprocess
import os
from datetime import datetime
from pathlib import Path


class GitHubBackup:
    def __init__(self, project_path=None):
        self.project_path = project_path or Path(__file__).parent
        os.chdir(self.project_path)
        
    def check_git_installed(self):
        """檢查是否已安裝 Git"""
        try:
            result = subprocess.run(
                ['git', '--version'],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                universal_newlines=True,
                check=True
            )
            print(f"✓ Git 已安裝: {result.stdout.strip()}")
            return True
        except (subprocess.CalledProcessError, FileNotFoundError):
            print("✗ 未安裝 Git")
            print("請先安裝 Git: https://git-scm.com/download/win")
            return False
    
    def init_git_repo(self):
        """初始化 Git 儲存庫"""
        if not os.path.exists('.git'):
            print("\n正在初始化 Git 儲存庫...")
            subprocess.run(['git', 'init'], check=True)
            print("✓ Git 儲存庫已初始化")
        else:
            print("✓ Git 儲存庫已存在")
    
    def create_gitignore(self):
        """創建 .gitignore 檔案"""
        gitignore_content = """# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
*.egg-info/

# 輸出資料夾
selected_images/

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db
desktop.ini

# 備份檔案
*.bak
*.tmp
"""
        gitignore_path = self.project_path / '.gitignore'
        if not gitignore_path.exists():
            with open(gitignore_path, 'w', encoding='utf-8') as f:
                f.write(gitignore_content)
            print("✓ 已創建 .gitignore")
        else:
            print("✓ .gitignore 已存在")
    
    def add_and_commit(self, message=None):
        """添加檔案並提交"""
        if message is None:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            message = f"自動備份 - {timestamp}"
        
        print("\n正在添加檔案...")
        subprocess.run(['git', 'add', '.'], check=True)
        
        print(f"正在提交變更: {message}")
        try:
            subprocess.run(['git', 'commit', '-m', message], check=True)
            print("✓ 變更已提交")
            return True
        except subprocess.CalledProcessError:
            print("ℹ 沒有新的變更需要提交")
            return False
    
    def setup_remote(self, repo_url):
        """設置遠端儲存庫"""
        try:
            # 檢查是否已有 remote
            result = subprocess.run(
                ['git', 'remote', 'get-url', 'origin'],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                universal_newlines=True
            )
            
            if result.returncode == 0:
                current_url = result.stdout.strip()
                print(f"✓ 遠端儲存庫已設置: {current_url}")
                
                if current_url != repo_url:
                    print(f"更新遠端儲存庫 URL 為: {repo_url}")
                    subprocess.run(['git', 'remote', 'set-url', 'origin', repo_url], check=True)
            else:
                print(f"正在添加遠端儲存庫: {repo_url}")
                subprocess.run(['git', 'remote', 'add', 'origin', repo_url], check=True)
                print("✓ 遠端儲存庫已添加")
        except subprocess.CalledProcessError as e:
            print(f"✗ 設置遠端儲存庫時發生錯誤: {e}")
            return False
        return True
    
    def push_to_github(self, branch='main'):
        """推送到 GitHub"""
        print(f"\n正在推送到 GitHub ({branch} 分支)...")
        try:
            # 檢查是否有提交
            result = subprocess.run(
                ['git', 'rev-parse', 'HEAD'],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                universal_newlines=True
            )
            
            if result.returncode != 0:
                print("✗ 沒有任何提交，無法推送")
                print("請先使用 add_and_commit() 創建提交")
                return False
            
            # 獲取當前分支名稱
            result = subprocess.run(
                ['git', 'branch', '--show-current'],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                universal_newlines=True
            )
            
            current_branch = result.stdout.strip()
            
            # 如果當前分支不是目標分支，則重命名
            if current_branch and current_branch != branch:
                print(f"正在將分支 '{current_branch}' 重命名為 '{branch}'...")
                subprocess.run(['git', 'branch', '-M', branch], check=True)
            elif not current_branch:
                # 如果沒有當前分支（detached HEAD），創建新分支
                print(f"正在創建分支 '{branch}'...")
                subprocess.run(['git', 'checkout', '-b', branch], check=True)
            
            # 推送
            print(f"正在推送到遠端儲存庫...")
            subprocess.run(['git', 'push', '-u', 'origin', branch], check=True)
            print("✓ 成功推送到 GitHub！")
            return True
            
        except subprocess.CalledProcessError as e:
            print(f"✗ 推送失敗: {e}")
            print("\n可能的原因：")
            print("1. 尚未設置 GitHub 遠端儲存庫")
            print("2. 沒有權限（需要設置 SSH 金鑰或個人訪問令牌）")
            print("3. 網路連線問題")
            print("\n建議解決方案：")
            print("- 使用個人訪問令牌（PAT）進行身份驗證")
            print("  前往: https://github.com/settings/tokens")
            print("- 或設置 SSH 金鑰")
            print("  參考: https://docs.github.com/zh/authentication/connecting-to-github-with-ssh")
            return False
    
    def backup(self, repo_url=None, commit_message=None):
        """執行完整備份流程"""
        print("=" * 60)
        print("GitHub 自動備份工具")
        print("=" * 60)
        
        # 檢查 Git
        if not self.check_git_installed():
            return False
        
        # 初始化
        self.init_git_repo()
        self.create_gitignore()
        
        # 提交變更
        has_changes = self.add_and_commit(commit_message)
        
        # 如果提供了儲存庫 URL，設置並推送
        if repo_url:
            if self.setup_remote(repo_url):
                self.push_to_github()
        else:
            print("\n⚠ 未提供 GitHub 儲存庫 URL")
            print("如需推送到 GitHub，請提供儲存庫 URL")
            print("範例: https://github.com/yourusername/your-repo.git")
        
        print("\n" + "=" * 60)
        print("備份完成！")
        print("=" * 60)
        return True


def main():
    """主程式"""
    print("\n歡迎使用 GitHub 自動備份工具！\n")
    
    # 創建備份實例
    backup = GitHubBackup()
    
    # 詢問是否要推送到 GitHub
    print("請選擇操作：")
    print("1. 僅本地提交（不上傳到 GitHub）")
    print("2. 提交並推送到 GitHub")
    
    choice = input("\n請輸入選項 (1 或 2): ").strip()
    
    repo_url = None
    if choice == '2':
        print("\n請先在 GitHub 上創建一個新的儲存庫")
        print("然後複製儲存庫的 URL（例如：https://github.com/yourusername/image-viewer.git）")
        repo_url = input("\n請輸入 GitHub 儲存庫 URL: ").strip()
        
        if not repo_url:
            print("未輸入 URL，將僅執行本地提交")
    
    # 自訂提交訊息
    custom_message = input("\n請輸入提交訊息（直接按 Enter 使用預設訊息）: ").strip()
    commit_message = custom_message if custom_message else None
    
    # 執行備份
    backup.backup(repo_url, commit_message)
    
    input("\n按 Enter 鍵退出...")


if __name__ == "__main__":
    main()
