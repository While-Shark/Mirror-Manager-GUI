from .base import BaseManager

class MavenManager(BaseManager):
    def __init__(self):
        super().__init__()
        self.name = "Maven"
        self.id = "maven"
        self.description = "Java 项目构建工具的依赖库，配置国内镜像加速下载。"
        self.default_mirrors = {
            "阿里云 (Aliyun)": "https://maven.aliyun.com/repository/public"
        }

    def get_test_url(self, base_url: str) -> str:
        return f"{base_url.rstrip('/')}/"

    def get_config_cmd(self, url: str, name: str) -> str:
        return f"""# --- [{name}] Maven 镜像配置 ---
# 请将以下内容添加到 ~/.m2/settings.xml 或 Windows 的 %USERPROFILE%\\.m2\\settings.xml:

<mirrors>
    <mirror>
        <id>{name}</id>
        <mirrorOf>central</mirrorOf>
        <url>{url}</url>
    </mirror>
</mirrors>
"""
