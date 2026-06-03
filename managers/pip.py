from .base import BaseManager

class PipManager(BaseManager):
    def __init__(self):
        super().__init__()
        self.name = "Pip"
        self.id = "pip"
        self.description = "Python 的包管理器，官方源下载慢成蜗牛？国内镜像带你起飞。"
        self.default_mirrors = {
            "清华大学 (TUNA)": "https://pypi.tuna.tsinghua.edu.cn",
            "阿里云 (Aliyun)": "https://mirrors.aliyun.com/pypi",
            "中国科学技术大学 (USTC)": "https://pypi.mirrors.ustc.edu.cn",
            "豆瓣 (Douban)": "https://pypi.douban.com"
        }

    def get_test_url(self, base_url: str) -> str:
        return f"{base_url}/simple/pip/"

    def get_config_cmd(self, url: str, name: str) -> str:
        return f"""# --- [{name}] Pip 镜像配置 ---
# Windows (CMD):
pip config set global.index-url {url}/simple/

# Linux/macOS:
pip config set global.index-url {url}/simple/
"""
