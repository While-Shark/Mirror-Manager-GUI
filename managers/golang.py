from .base import BaseManager

class GolangManager(BaseManager):
    def __init__(self):
        super().__init__()
        self.name = "Golang"
        self.id = "golang"
        self.description = "Go 语言模块下载代理，解决模块拉取失败。"
        self.default_mirrors = {
            "Goproxy.cn (推荐)": "https://goproxy.cn",
            "阿里云 (Aliyun)": "https://mirrors.aliyun.com/goproxy/"
        }

    def get_test_url(self, base_url: str) -> str:
        return f"{base_url.rstrip('/')}/"

    def get_config_cmd(self, url: str, name: str) -> str:
        return f"""# --- [{name}] Golang 镜像配置 ---
# Windows (CMD):
setx GOPROXY "{url},direct"

# Linux/macOS:
export GOPROXY="{url},direct"
# (建议添加到 ~/.bashrc 或 ~/.zshrc)
"""
