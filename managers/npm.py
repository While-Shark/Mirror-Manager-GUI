from .base import BaseManager

class NpmManager(BaseManager):
    def __init__(self):
        super().__init__()
        self.name = "NPM"
        self.id = "npm"
        self.description = "Node.js 包管理器，国内镜像源秒下依赖。"
        self.default_mirrors = {
            "淘宝 (Taobao)": "https://registry.npmmirror.com",
            "腾讯 (Tencent)": "https://mirrors.cloud.tencent.com/npm/",
            "华为云 (Huawei)": "https://mirrors.huaweicloud.com/repository/npm/"
        }

    def get_test_url(self, base_url: str) -> str:
        return f"{base_url.rstrip('/')}/"

    def get_config_cmd(self, url: str, name: str) -> str:
        return f"""# --- [{name}] NPM 镜像配置 ---
# Windows (CMD):
npm config set registry {url}

# Linux/macOS:
npm config set registry {url}
"""
