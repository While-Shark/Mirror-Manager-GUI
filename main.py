import streamlit as st
import requests
import time
import json
import os
from managers.conda import CondaManager
from managers.pip import PipManager
from managers.npm import NpmManager
from managers.maven import MavenManager
from managers.huggingface import HuggingFaceManager
from managers.golang import GolangManager
from managers.rust import RustManager
from managers.homebrew import HomebrewManager
from managers.nvm import NvmManager
from managers.git import GitManager
from managers.gradle import GradleManager # 新增

CONFIG_FILE = "mirrors_config.json"

# 初始化管理器
managers = {
    "conda": CondaManager(),
    "pip": PipManager(),
    "npm": NpmManager(),
    "maven": MavenManager(),
    "gradle": GradleManager(), # 新增
    "hf": HuggingFaceManager(),
    "golang": GolangManager(),
    "rust": RustManager(),
    "homebrew": HomebrewManager(),
    "nvm": NvmManager(),
    "git": GitManager()
}

def load_all_mirrors():
    default_data = {mid: mgr.default_mirrors.copy() for mid, mgr in managers.items()}
    
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                for mid in managers:
                    if mid not in data:
                        data[mid] = default_data[mid]
                return data
        except:
            pass
    
    save_all_mirrors(default_data)
    return default_data

def save_all_mirrors(data):
    with open(CONFIG_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

if 'config' not in st.session_state:
    st.session_state.config = load_all_mirrors()
if 'results' not in st.session_state:
    st.session_state.results = {}

st.set_page_config(page_title="镜像管理全能工具", layout="wide")
st.title("🛠️ 镜像站全能管理器")

# 侧边栏管理功能
with st.sidebar:
    st.header("⚙️ 镜像源管理")
    selected_tab = st.selectbox("选择要修改的软件", list(managers.keys()), format_func=lambda x: managers[x].name)
    
    with st.expander("➕ 添加/修改源"):
        with st.form("edit_form"):
            new_name = st.text_input("名称")
            new_url = st.text_input("URL")
            if st.form_submit_button("保存"):
                if new_name and new_url:
                    st.session_state.config[selected_tab][new_name] = managers[selected_tab].process_url(new_url)
                    save_all_mirrors(st.session_state.config)
                    st.success("已保存")
                    st.rerun()

    if st.button("🔄 恢复默认设置"):
        st.session_state.config[selected_tab] = managers[selected_tab].default_mirrors.copy()
        save_all_mirrors(st.session_state.config)
        st.rerun()

# 主界面 Tabs (通过 st.tabs 动态创建)
tab_names = [mgr.name for mgr in managers.values()]
tab_objs = st.tabs(tab_names)

for i, (mid, mgr) in enumerate(managers.items()):
    with tab_objs[i]:
        st.subheader(f"{mgr.name} 镜像列表")
        st.info(mgr.description) # 新增描述展示
        
        if st.button(f"🚀 一键测速", key=f"btn_{mid}"):
            with st.spinner("正在检测..."):
                results = {}
                for name, url in st.session_state.config[mid].items():
                    test_url = mgr.get_test_url(url)
                    try:
                        start = time.time()
                        r = requests.get(test_url, timeout=3, allow_redirects=True)
                        latency = int((time.time() - start) * 1000)
                        status = "✅ 正常" if 200 <= r.status_code < 300 else f"❌ 错误({r.status_code})"
                    except:
                        status, latency = "❌ 无法连接", 99999
                    results[name] = {"状态": status, "延迟(ms)": latency}
                st.session_state.results[mid] = results
                st.rerun()

        res = st.session_state.results.get(mid, {})
        data = st.session_state.config[mid]
        
        col1, col2, col3, col4 = st.columns([2, 1, 1, 1])
        col1.write("**名称**"); col2.write("**状态**"); col3.write("**延迟**"); col4.write("**操作**")
        
        for name, url in data.items():
            r = res.get(name, {"状态": "-", "延迟(ms)": "-"})
            c1, c2, c3, c4 = st.columns([2, 1, 1, 1])
            c1.write(name)
            c2.write(r["状态"])
            c3.write(str(r["延迟(ms)"]))
            if c4.button("使用", key=f"use_{mid}_{name}"):
                st.session_state[f"selected_{mid}"] = url
        
        if f"selected_{mid}" in st.session_state:
            st.code(mgr.get_config_cmd(st.session_state[f"selected_{mid}"], "选中源"), language="bash")
