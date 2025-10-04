"""print("Hello Python!")
print("这是一个全新的测试文件")
"""
import sys
import os

print("=== 包位置验证 ===")
print(f"Python 路径: {sys.executable}")
print(f"Conda 环境: {os.path.dirname(sys.executable)}")

packages = ['pandas', 'numpy', 'matplotlib', 'seaborn', 'sklearn']

print("\n=== 包安装位置 ===")
for pkg in packages:
    try:
        if pkg == 'sklearn':
            import sklearn as module
        else:
            module = __import__(pkg)

        pkg_path = module.__file__
        # 检查是否在 Conda 环境路径中
        in_conda_env = 'ANACONDA3\\envs\\py310' in pkg_path
        status = "✓ Conda环境" if in_conda_env else "✗ 用户目录"
        print(f"{status} {pkg}: {pkg_path}")
    except ImportError as e:
        print(f"✗ 未安装 {pkg}: {e}")

print("\n=== Python 模块搜索路径 ===")
for i, path in enumerate(sys.path[:5]):  # 只显示前5个路径
    print(f"{i + 1}. {path}")