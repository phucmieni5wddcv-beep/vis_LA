"""
工具函数 - 辅助功能
"""

import numpy as np
from .config import DEFAULT_RANGE


def parse_vector_input(input_str, dim=None):
    """
    解析用户输入的向量

    Args:
        input_str: 用户输入的字符串
        dim: 期望的维度（如果指定，会验证维度）

    Returns:
        numpy数组表示的向量
    """
    try:
        # 尝试解析为列表或空格分隔的数字
        if '[' in input_str or '(' in input_str:
            # 移除括号并按逗号或空格分割
            cleaned = input_str.strip('[]()')
            values = [float(x.strip()) for x in cleaned.replace(',', ' ').split() if x.strip()]
        else:
            values = [float(x.strip()) for x in input_str.split() if x.strip()]

        vector = np.array(values)

        if dim is not None and len(vector) != dim:
            raise ValueError(f"Expected {dim}D vector, got {len(vector)}D")

        return vector

    except ValueError as e:
        raise ValueError(f"Invalid vector format: {e}. Use format like '1 2 3' or '[1, 2, 3]'")


def parse_matrix_input(input_str, rows=None, cols=None):
    """
    解析用户输入的矩阵

    Args:
        input_str: 用户输入的字符串
        rows: 期望的行数（如果指定）
        cols: 期望的列数（如果指定）

    Returns:
        numpy数组表示的矩阵
    """
    try:
        # 移除最外层括号
        input_str = input_str.strip()

        # 支持多种格式
        if '[' in input_str:
            # 格式: [[1,2],[3,4]] 或 [1,2;3,4]
            input_str = input_str.strip('[]')

            if ';' in input_str:
                rows_data = input_str.split(';')
            else:
                # 尝试检测行分隔
                rows_data = input_str.replace('],', ';').replace(' [', ' ').split(';')

            matrix = []
            for row in rows_data:
                row = row.strip('[]() ')
                values = [float(x.strip()) for x in row.replace(',', ' ').split() if x.strip()]
                matrix.append(values)
        else:
            # 空格分隔的数字，需要知道维度
            values = [float(x.strip()) for x in input_str.replace(',', ' ').split() if x.strip()]
            if rows and cols:
                matrix = [values[i*cols:(i+1)*cols] for i in range(rows)]
            else:
                raise ValueError("For space-separated input, specify rows and cols")

        result = np.array(matrix)

        if rows is not None and result.shape[0] != rows:
            raise ValueError(f"Expected {rows} rows, got {result.shape[0]}")

        if cols is not None and result.shape[1] != cols:
            raise ValueError(f"Expected {cols} columns, got {result.shape[1]}")

        return result

    except ValueError as e:
        raise ValueError(f"Invalid matrix format: {e}. Use format like '[[1,2],[3,4]]' or '1 2; 3 4'")


def validate_vector_operation(vectors, operation_type):
    """
    验证向量操作的合理性

    Args:
        vectors: 向量列表
        operation_type: 操作类型

    Returns:
        验证结果和错误信息
    """
    if not vectors:
        return False, "No vectors provided"

    # 检查所有向量维度是否一致
    dims = [len(v) for v in vectors]
    if len(set(dims)) > 1:
        return False, f"Vector dimensions must match. Got: {dims}"

    # 特定操作的验证
    if operation_type == 'cross' and dims[0] != 3:
        return False, "Cross product requires 3D vectors"

    if operation_type == 'triple' and any(d != 3 for d in dims):
        return False, "Triple product requires 3D vectors"

    return True, None


def calculate_plot_range(vectors, matrix=None):
    """
    计算合适的绘图范围

    Args:
        vectors: 向量列表
        matrix: 变换矩阵（可选）

    Returns:
        (x_min, x_max, y_min, y_max) 或 (x_min, x_max, y_min, y_max, z_min, z_max)
    """
    dim = len(vectors[0]) if vectors else 2

    # 收集所有关键点
    points = []

    for v in vectors:
        points.extend([coord for coord in v])
        if dim == 2:
            points.extend([coord * 2 for coord in v])  # 扩展范围

    if matrix is not None:
        # 添加变换后的点
        for v in vectors:
            transformed = matrix @ v
            points.extend([coord for coord in transformed])

    if not points:
        return DEFAULT_RANGE

    # 计算范围并添加padding
    padding = 0.5
    min_val = min(points) - padding
    max_val = max(points) + padding

    # 确保原点包含在内
    min_val = min(min_val, -DEFAULT_RANGE[2][0])
    max_val = max(max_val, DEFAULT_RANGE[2][1])

    return (-max(abs(min_val), abs(max_val)), max(abs(min_val), abs(max_val)))


def format_vector(vector, precision=2):
    """
    格式化向量为字符串

    Args:
        vector: numpy数组
        precision: 小数位数

    Returns:
        格式化的字符串
    """
    rounded = np.round(vector, precision)
    return f"({', '.join(map(str, rounded))})"


def format_matrix(matrix, precision=2):
    """
    格式化矩阵为字符串

    Args:
        matrix: numpy数组
        precision: 小数位数

    Returns:
        格式化的字符串
    """
    rounded = np.round(matrix, precision)
    rows = [' '.join(f'{val:>{precision+3}.{precision}f}' for val in row)
            for row in rounded]
    return '\n'.join(rows)


def get_operation_description(operation):
    """
    获取操作的描述

    Args:
        operation: 操作名称

    Returns:
        操作描述
    """
    descriptions = {
        'add': 'Vector Addition (v1 + v2)',
        'subtract': 'Vector Subtraction (v1 - v2)',
        'scalar': 'Scalar Multiplication (k * v)',
        'dot': 'Dot Product (v1 · v2)',
        'cross': 'Cross Product (v1 × v2)',
        'triple': 'Scalar Triple Product (v1 · (v2 × v3))',
        'transform': 'Linear Transformation (A * v)',
        'animate_transform': 'Animated Linear Transformation',
        'determinant': 'Determinant Visualization',
        'common': 'Common Transformations Gallery',
    }

    return descriptions.get(operation, operation)


def suggest_vector_dim(operation):
    """
    根据操作建议向量维度

    Args:
        operation: 操作类型

    Returns:
        建议的维度
    """
    if operation in ['cross', 'triple']:
        return 3
    elif operation in ['transform', 'determinant', 'common']:
        return 2
    else:
        return None  # 用户选择


def get_example_input(operation):
    """
    获取示例输入

    Args:
        operation: 操作类型

    Returns:
        示例输入的描述
    """
    examples = {
        'add': 'Example: v1 = [2, 1], v2 = [1, 3]',
        'subtract': 'Example: v1 = [3, 2], v2 = [1, 1]',
        'scalar': 'Example: v = [2, 1], scalar = 2',
        'dot': 'Example: v1 = [3, 1], v2 = [2, 2]',
        'cross': 'Example: v1 = [1, 0, 0], v2 = [0, 1, 0]',
        'triple': 'Example: v1 = [1, 1, 1], v2 = [1, 0, 0], v3 = [0, 1, 0]',
        'transform': 'Example: matrix = [[2, 1], [0, 2]]',
    }

    return examples.get(operation, 'Enter numeric values')
