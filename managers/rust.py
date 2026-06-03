from .base import BaseManager

class RustManager(BaseManager):
    def __init__(self):
        super().__init__()
        self.name = "Rust (Crates.io)"
        self.id = "rust"
        self.description = "Rust 包管理镜像，解决 Crates.io 访问缓慢问题。"
        self.default_mirrors = {
            "清华大学 (TUNA)": "https://mirrors.tuna.tsinghua.edu.cn/crates.io-index"
        }

    def get_test_url(self, base_url: str) -> str:
        return f"{base_url.rstrip('/')}/"

    def get_config_cmd(self, url: str, name: str) -> str:
        return f"""# --- [{name}] Rust 镜像配置 ---
# 请将以下内容添加到 ~/.cargo/config 或 Windows 的 %USERPROFILE%\\.cargo\\config:

[source.crates-io]
registry = "https://github.com/rust-lang/crates.io-index"
replace-with = 'mirrors'
[source.mirrors]
registry = "{url}"
"""
