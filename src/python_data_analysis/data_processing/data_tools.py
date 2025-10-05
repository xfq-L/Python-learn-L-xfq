"""
这个文件是数据处理工具集
我们把常用的功能写成函数，方便重复使用

"""

import pandas as pd


def clean_data(df):
    """
    数据清洗函数：清理数据中的问题
    就像洗菜一样，把数据弄干净
    """
    # 删除空值（就像去掉坏掉的菜叶）
    df_clean = df.dropna()
    # 重置索引（让行号重新从0开始排列）
    df_clean = df_clean.reset_index(drop=True)
    return df_clean


def add_age_group(df, age_column='年龄'):
    """
    添加年龄分组：根据年龄自动分组成年人/未成年人
    """
    # 创建一个新列，根据年龄判断
    df['年龄分组'] = df[age_column].apply(lambda x: '成年人' if x >= 18 else '未成年人')
    return df


# 测试代码：只有直接运行这个文件时才执行
if __name__ == "__main__":
    # 创建测试数据
    test_data = {'姓名': ['张三', '李四', '王五'],
                 '年龄': [17, 25, 30]}
    test_df = pd.DataFrame(test_data)
    print("原始数据:")
    print(test_df)

    # 测试我们的函数
    result_df = add_age_group(test_df)
    print("\n添加分组后的数据:")
    print(result_df)