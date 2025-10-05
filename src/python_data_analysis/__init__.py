# 让顶层可以直接 import 常用函数（按需增减）
try:
    from .data_processing.data_tools import clean_data, add_age_group  # noqa: F401
except Exception:
    pass

# 版本号查询（安装后可用）
try:
    from importlib.metadata import version, PackageNotFoundError  # py>=3.8
    __version__ = version("python-data-analysis")
except Exception:
    __version__ = "0.0.0"