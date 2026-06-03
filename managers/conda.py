from .base import BaseManager

class CondaManager(BaseManager):
    def __init__(self):
        super().__init__()
        self.name = "Conda"
        self.id = "conda"
        self.description = "Conda 环境管理工具。配置镜像加速下载包。"
        self.default_mirrors = {
            "清华大学 (Tsinghua)": "https://mirrors.tuna.tsinghua.edu.cn/anaconda",
            "北京外国语大学 (BFSU)": "https://mirrors.bfsu.edu.cn/anaconda"
        }

    def get_test_url(self, base_url: str) -> str:
        return f"{base_url.rstrip('/')}/pkgs/main/noarch/repodata.json"

    def get_config_cmd(self, url: str, name: str) -> str:
        return f"""# --- [{name}] Conda 镜像配置 ---
# Windows (CMD):
conda config --add channels {url}/pkgs/main
conda config --add channels {url}/pkgs/free
conda config --set show_channel_urls yes

# Linux/macOS:
conda config --add channels {url}/pkgs/main
conda config --add channels {url}/pkgs/free
conda config --set show_channel_urls yes
"""
