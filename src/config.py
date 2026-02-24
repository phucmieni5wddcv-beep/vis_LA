"""
可视化配置参数 - 3Blue1brown风格配色和样式
"""

import matplotlib
import matplotlib.pyplot as plt
import numpy as np

# Global flag to control whether plots are shown (for web vs terminal)
# This is set by the application that imports this module
SHOW_PLOTS = True

# 3Blue1brown风格配色方案
COLORS = {
    'vector_1': '#1f77b4',      # 蓝色
    'vector_2': '#ff7f0e',      # 橙色
    'vector_3': '#2ca02c',      # 绿色
    'result': '#d62728',        # 红色 - 用于结果
    'grid': '#e0e0e0',          # 浅灰色 - 用于网格
    'axis': '#666666',          # 深灰色 - 用于坐标轴
    'background': '#ffffff',    # 白色背景
    'text': '#333333',          # 文字颜色
    'projection': '#9467bd',    # 紫色 - 用于投影
}

# 样式配置
PLOT_STYLE = {
    'figure_size': (10, 8),  # Standard aspect ratio for better display
    'grid_alpha': 0.3,
    'line_width': 2,
    'arrow_width': 0.015,
    'head_width': 0.05,
    'head_length': 0.1,
    'font_size': 12,
    'title_font_size': 14,
    'dpi': 100,
}

# 动画配置
ANIMATION = {
    'frames': 60,
    'interval': 50,
    'easing': 'easeInOutQuad',
}

# 坐标范围默认值
DEFAULT_RANGE = {
    '2d': (-5, 5),
    '3d': (-3, 3),
}

# 网格密度
GRID_DENSITY = {
    '2d': 11,  # For range -5 to 5, this gives 1.0 unit spacing
    '3d': 5,
}


def setup_plot_style():
    """设置matplotlib的绘图样式以匹配3Blue1brown风格"""
    try:
        plt.style.use('seaborn-v0_8-whitegrid')
    except (OSError, ValueError):
        try:
            plt.style.use('seaborn-whitegrid')
        except (OSError, ValueError):
            plt.style.use('ggplot')

    plt.rcParams.update({
        'figure.figsize': PLOT_STYLE['figure_size'],
        'font.size': PLOT_STYLE['font_size'],
        'axes.labelsize': PLOT_STYLE['font_size'],
        'axes.titlesize': PLOT_STYLE['title_font_size'],
        'xtick.labelsize': PLOT_STYLE['font_size'],
        'ytick.labelsize': PLOT_STYLE['font_size'],
        'legend.fontsize': PLOT_STYLE['font_size'],
        'axes.grid': True,
        'grid.alpha': PLOT_STYLE['grid_alpha'],
        'lines.linewidth': PLOT_STYLE['line_width'],
    })


def get_color(color_name):
    """获取指定颜色"""
    return COLORS.get(color_name, '#333333')


def plot_vector_2d(ax, vector, color, label=None, alpha=1.0):
    """在2D坐标系中绘制向量"""
    return ax.arrow(0, 0, vector[0], vector[1],
                    head_width=PLOT_STYLE['head_width'],
                    head_length=PLOT_STYLE['head_length'],
                    fc=color, ec=color,
                    width=PLOT_STYLE['arrow_width'],
                    length_includes_head=True,
                    label=label,
                    alpha=alpha)


def plot_vector_3d(ax, vector, color, label=None, alpha=1.0):
    """在3D坐标系中绘制向量"""
    return ax.quiver(0, 0, 0, vector[0], vector[1], vector[2],
                     color=color, arrow_length_ratio=0.1,
                     label=label, alpha=alpha)


def setup_2d_grid(ax, x_range=None, y_range=None, density=None):
    """设置2D网格"""
    if x_range is None:
        x_range = DEFAULT_RANGE['2d']
    if y_range is None:
        y_range = DEFAULT_RANGE['2d']
    if density is None:
        density = GRID_DENSITY['2d']

    x = np.linspace(x_range[0], x_range[1], density)
    y = np.linspace(y_range[0], y_range[1], density)
    X, Y = np.meshgrid(x, y)
    return X, Y


def setup_3d_grid(ax, x_range=None, y_range=None, z_range=None, density=None):
    """设置3D网格"""
    if x_range is None:
        x_range = DEFAULT_RANGE['3d']
    if y_range is None:
        y_range = DEFAULT_RANGE['3d']
    if z_range is None:
        z_range = DEFAULT_RANGE['3d']
    if density is None:
        density = GRID_DENSITY['3d']

    x = np.linspace(x_range[0], x_range[1], density)
    y = np.linspace(y_range[0], y_range[1], density)
    z = np.linspace(z_range[0], z_range[1], density)
    X, Y, Z = np.meshgrid(x, y, z)
    return X, Y, Z
