# 创建虚拟环境
```sh
# 在当前目录创建一个名为 .venv 的虚拟环境
python3 -m venv .venv
```

# 激活
```sh
# macOS / Linux (zsh/bash)
source .venv/bin/activate
```

# 安装依赖
```sh
pip install requests          # 装包
pip install -r requirements.txt  # 按文件批量装
pip list                      # 查看已装包
```

# 导出依赖
```sh
pip freeze > requirements.txt
```

# 退出
```sh
deactivate        # 退出虚拟环境（只是退出，不删除）
rm -rf .venv      # 删除整个虚拟环境，随时可重建
```

# 常用要点
- .venv 不要提交到 git，在 .gitignore 里加一行 .venv/
- 虚拟环境是可丢弃的：删掉重建，再 pip install -r requirements.txt 即可恢复，所以真正要维护的是 requirements.txt
- 不激活也能用：直接跑 .venv/bin/python script.py 或 .venv/bin/pip install xxx，适合脚本、cron 场景 VS Code / Qoder 打开项目后选择 .venv/bin/python 作为解释器即可自动使用