from .base import BaseManager

class HuggingFaceManager(BaseManager):
    def __init__(self):
        super().__init__()
        self.name = "Hugging Face"
        self.id = "huggingface"
        self.description = "下载模型/数据集卡顿？使用 HF 镜像加速。"
        self.default_mirrors = {
            "HF-Mirror (推荐)": "https://hf-mirror.com"
        }

    def get_test_url(self, base_url: str) -> str:
        return f"{base_url.rstrip('/')}/"

    def get_config_cmd(self, url: str, name: str) -> str:
        return f"""# --- [{name}] Hugging Face 镜像配置 ---
# Windows (CMD):
setx HF_ENDPOINT "{url}"

# Linux/macOS:
export HF_ENDPOINT={url}
# (建议添加到 ~/.bashrc 或 ~/.zshrc)
"""
