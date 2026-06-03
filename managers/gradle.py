from .base import BaseManager

class GradleManager(BaseManager):
    def __init__(self):
        super().__init__()
        self.name = "Gradle"
        self.id = "gradle"
        self.description = "Gradle 构建工具镜像，加速依赖下载。"
        self.default_mirrors = {
            "阿里云 (Aliyun)": "https://maven.aliyun.com/repository/public"
        }

    def get_test_url(self, base_url: str) -> str:
        return f"{base_url.rstrip('/')}/"

    def get_config_cmd(self, url: str, name: str) -> str:
        return f"""# --- [{name}] Gradle 镜像配置 ---
# 请在项目根目录的 build.gradle 中添加：
repositories {{
    maven {{ url '{url}' }}
}}

# 或在 ~/.gradle/init.gradle 中配置全局镜像：
allprojects {{
    repositories {{
        all {{
            ArtifactRepository repo ->
            if (repo instanceof MavenArtifactRepository) {{
                url = '{url}'
            }}
        }}
    }}
}}
"""
