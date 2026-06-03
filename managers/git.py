from .base import BaseManager

class GitManager(BaseManager):
    def __init__(self):
        super().__init__()
        self.name = "Git"
        self.id = "git"
        self.description = "全球最大的源码托管库，拉取代码慢？用加速镜像一秒搞定。"
        self.default_mirrors = {
            "GitClone (推荐)": "https://gitclone.com/",
            "FastGit (Github)": "https://hub.fastgit.xyz/"
        }

    def get_test_url(self, base_url: str) -> str:
        return f"{base_url.rstrip('/')}/"

    def get_config_cmd(self, url: str, name: str) -> str:
        return f"""# --- [{name}] Git 配置 ---
# Windows/Linux/macOS:
git config --global url.{url}.insteadOf https://github.com/
"""
