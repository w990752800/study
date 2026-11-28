# conda

1. 下载miniconda

```sh
# 查看conda版本
conda --version

# 创建一个名为 langchain1.2 的环境，指定 Python 版本是 3.13.12
conda create --name langchain1.2 python=3.13.12

# 查看 anconda 安装好的 python 环境
conda env list

# 初始化虚拟环境（执行完此指令，重新启动命令行窗口）
conda init 

# 在命令行窗口切换到某 python 环境
conda activate langchain1.2

# 验证 python 版本
(langchain1.2) C:\Users\shkstart>python -V

# 在命令行退出当前 python 环境
(langchain1.2) C:\Users\shkst>conda deactivate

# 删除一个已有的 anconda 管理的 python 环境
conda remove --name langchain1.2 --all

# 查看已安装的包
conda list

# 安装包
conda install xxx



```