# W1 入门文件：验证本机 Python 环境可用
# 运行方法：在本文件所在目录执行 python hello.py
# 用途：个人实训仓库的第一条真实提交（手册 4.1 第 3 条）

import sys
import platform

print("Python 版本：", platform.python_version())
print("解释器位置：", sys.executable)
print("1 到 5 求和：", sum([1, 2, 3, 4, 5]))
print("环境检查通过，这是我在个人仓库的第一条真实提交。")
