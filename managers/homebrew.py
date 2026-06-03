from .base import BaseManager

class HomebrewManager(BaseManager):
    def __init__(self):
        super().__init__()
        self.name = "Homebrew"
        self.id = "homebrew"
        self.description = "macOS 必备包管理器，设置镜像加速安装。"
        self.default_mirrors = {
            "清华大学 (TUNA)": "https://mirrors.tuna.tsinghua.edu.cn/git/homebrew/brew.git"
        }

    def get_test_url(self, base_url: str) -> str:
        return f"{base_url.rstrip('/')}/"

    def get_config_cmd(self, url: str, name: str) -> str:
        return f"""# --- [{name}] Homebrew 镜像配置 ---
# macOS/Linux:
git -C "$(brew --repo)" remote set-url origin {url}
git -C "$(brew --repo homebrew/core)" remote set-url origin https://mirrors.tuna.tsinghua.edu.cn/git/homebrew/homebrew-core.git
brew update
"""
