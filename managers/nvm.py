from .base import BaseManager

class NvmManager(BaseManager):
    def __init__(self):
        super().__init__()
        self.name = "NVM (Node Version Manager)"
        self.id = "nvm"
        self.description = "安装 Node.js 版本下载慢？设置镜像，秒下二进制。"
        self.default_mirrors = {
            "淘宝 (Taobao)": "https://npmmirror.com/mirrors/node/",
            "华为云 (Huawei)": "https://mirrors.huaweicloud.com/nodejs/"
        }

    def get_test_url(self, base_url: str) -> str:
        return f"{base_url.rstrip('/')}/"

    def get_config_cmd(self, url: str, name: str) -> str:
        return f"""# --- [{name}] NVM 镜像配置 ---
# Windows (CMD):
setx NVM_NODEJS_ORG_MIRROR "{url}"

# Linux/macOS:
export NVM_NODEJS_ORG_MIRROR={url}
# (建议添加到 ~/.bashrc 或 ~/.zshrc)
"""
