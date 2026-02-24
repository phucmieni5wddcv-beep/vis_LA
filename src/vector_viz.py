"""
向量可视化模块 - 实现向量的绘制和运算可视化
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from .config import (
    setup_plot_style, get_color, plot_vector_2d, plot_vector_3d,
    setup_2d_grid, DEFAULT_RANGE, PLOT_STYLE
)


class VectorVisualizer:
    """向量可视化类"""

    def __init__(self, dim=2):
        """
        初始化向量可视化器

        Args:
            dim: 维度 (2 或 3)
        """
        self.dim = dim
        setup_plot_style()

    def plot_single_vector(self, vector, title="Vector", show=True):
        """
        绘制单个向量

        Args:
            vector: 向量 (list 或 numpy array)
            title: 图表标题
            show: 是否显示图表
        """
        vector = np.array(vector)
        if self.dim == 2:
            fig, ax = self._setup_2d_plot()
            plot_vector_2d(ax, vector, get_color('vector_1'), label=f'$\\vec{{v}}$')
            self._add_annotations(ax, vector)
        else:
            fig, ax = self._setup_3d_plot()
            plot_vector_3d(ax, vector, get_color('vector_1'), label=f'$\\vec{{v}}$')

        ax.set_title(title)
        ax.legend()

        if show:
            plt.show()
        return fig, ax

    def plot_vector_addition(self, v1, v2, title="Vector Addition", show=True):
        """
        可视化向量加法

        Args:
            v1: 第一个向量
            v2: 第二个向量
            title: 图表标题
            show: 是否显示图表
        """
        v1 = np.array(v1)
        v2 = np.array(v2)
        result = v1 + v2

        if self.dim == 2:
            fig, ax = self._setup_2d_plot()

            # 绘制原始向量
            plot_vector_2d(ax, v1, get_color('vector_1'), label=f'$\\vec{{v_1}}$')
            plot_vector_2d(ax, v2, get_color('vector_2'), label=f'$\\vec{{v_2}}$')

            # 绘制平行四边形法则
            ax.arrow(v1[0], v1[1], v2[0], v2[1],
                    head_width=PLOT_STYLE['head_width'],
                    head_length=PLOT_STYLE['head_length'],
                    fc=get_color('vector_2'), ec=get_color('vector_2'),
                    width=PLOT_STYLE['arrow_width'],
                    length_includes_head=True, linestyle='--', alpha=0.5)

            ax.arrow(v2[0], v2[1], v1[0], v1[1],
                    head_width=PLOT_STYLE['head_width'],
                    head_length=PLOT_STYLE['head_length'],
                    fc=get_color('vector_1'), ec=get_color('vector_1'),
                    width=PLOT_STYLE['arrow_width'],
                    length_includes_head=True, linestyle='--', alpha=0.5)

            # 绘制结果向量
            plot_vector_2d(ax, result, get_color('result'),
                          label=f'$\\vec{{v_1}} + \\vec{{v_2}} = ({result[0]}, {result[1]})$')

            # 添加虚线辅助线
            ax.plot([v1[0], result[0]], [v1[1], result[1]], '--', alpha=0.3)
            ax.plot([v2[0], result[0]], [v2[1], result[1]], '--', alpha=0.3)

            self._add_annotations(ax, v1, 'v₁')
            self._add_annotations(ax, v2, 'v₂')
            self._add_annotations(ax, result, 'v₁+v₂')

        else:
            fig, ax = self._setup_3d_plot()
            plot_vector_3d(ax, v1, get_color('vector_1'), label=f'$\\vec{{v_1}}$')
            plot_vector_3d(ax, v2, get_color('vector_2'), label=f'$\\vec{{v_2}}$')
            plot_vector_3d(ax, result, get_color('result'),
                          label=f'$\\vec{{v_1}} + \\vec{{v_2}}$')

        ax.set_title(title)
        ax.legend()

        if show:
            plt.show()
        return fig, ax

    def plot_scalar_multiplication(self, vector, scalar, title="Scalar Multiplication", show=True):
        """
        可视化数乘运算

        Args:
            vector: 向量
            scalar: 标量
            title: 图表标题
            show: 是否显示图表
        """
        vector = np.array(vector)
        result = scalar * vector

        if self.dim == 2:
            fig, ax = self._setup_2d_plot()

            # 绘制原始向量
            plot_vector_2d(ax, vector, get_color('vector_1'),
                          label=f'$\\vec{{v}} = ({vector[0]}, {vector[1]})$')

            # 绘制缩放后的向量
            plot_vector_2d(ax, result, get_color('result'),
                          label=f'${scalar}\\vec{{v}} = ({result[0]}, {result[1]})$')

            # 添加辅助虚线
            if scalar > 0:
                ax.plot([vector[0], result[0]], [vector[1], result[1]],
                       '--', alpha=0.3, color=get_color('axis'))

        else:
            fig, ax = self._setup_3d_plot()
            plot_vector_3d(ax, vector, get_color('vector_1'),
                          label=f'$\\vec{{v}}$')
            plot_vector_3d(ax, result, get_color('result'),
                          label=f'${scalar}\\vec{{v}}$')

        ax.set_title(title)
        ax.legend()

        if show:
            plt.show()
        return fig, ax

    def plot_vector_subtraction(self, v1, v2, title="Vector Subtraction", show=True):
        """
        可视化向量减法

        Args:
            v1: 被减向量
            v2: 减向量
            title: 图表标题
            show: 是否显示图表
        """
        v1 = np.array(v1)
        v2 = np.array(v2)
        result = v1 - v2

        if self.dim == 2:
            fig, ax = self._setup_2d_plot()

            # 绘制v1
            plot_vector_2d(ax, v1, get_color('vector_1'), label=f'$\\vec{{v_1}}$')

            # 绘制v2（从v1的终点开始）
            ax.arrow(v1[0], v1[1], -v2[0], -v2[1],
                    head_width=PLOT_STYLE['head_width'],
                    head_length=PLOT_STYLE['head_length'],
                    fc=get_color('vector_2'), ec=get_color('vector_2'),
                    width=PLOT_STYLE['arrow_width'],
                    length_includes_head=True, linestyle='--', alpha=0.5)

            # 绘制结果
            plot_vector_2d(ax, result, get_color('result'),
                          label=f'$\\vec{{v_1}} - \\vec{{v_2}}$')

            # 绘制从原点到v2的向量（参考）
            plot_vector_2d(ax, v2, get_color('vector_2'),
                          label=f'$\\vec{{v_2}}$', alpha=0.5)

        else:
            fig, ax = self._setup_3d_plot()
            plot_vector_3d(ax, v1, get_color('vector_1'), label=f'$\\vec{{v_1}}$')
            plot_vector_3d(ax, v2, get_color('vector_2'), label=f'$\\vec{{v_2}}$')
            plot_vector_3d(ax, result, get_color('result'),
                          label=f'$\\vec{{v_1}} - \\vec{{v_2}}$')

        ax.set_title(title)
        ax.legend()

        if show:
            plt.show()
        return fig, ax

    def animate_scalar_multiplication(self, vector, max_scalar=2, steps=50):
        """
        动画展示数乘运算

        Args:
            vector: 向量
            max_scalar: 最大标量值
            steps: 动画步数
        """
        vector = np.array(vector)
        scalars = np.linspace(0, max_scalar, steps)

        if self.dim == 2:
            fig, ax = self._setup_2d_plot()
            arrow = plot_vector_2d(ax, vector * 0, get_color('result'))

            def update(frame):
                arrow.set_data([0, vector[0] * scalars[frame]], [0, vector[1] * scalars[frame]])
                ax.set_title(f'Scalar Multiplication: {scalars[frame]:.2f} $\\times$ $\\vec{{v}}$')
                return arrow,

        else:
            fig, ax = self._setup_3d_plot()
            quiver = plot_vector_3d(ax, vector * 0, get_color('result'))

            def update(frame):
                nonlocal quiver
                quiver.remove()
                scaled_vector = vector * scalars[frame]
                quiver = plot_vector_3d(ax, scaled_vector, get_color('result'))
                ax.set_title(f'Scalar Multiplication: {scalars[frame]:.2f} $\\times$ $\\vec{{v}}$')
                return quiver,

        ani = FuncAnimation(fig, update, frames=steps, interval=50, blit=False)
        plt.show()
        return ani

    def _setup_2d_plot(self):
        """设置2D绘图"""
        fig, ax = plt.subplots(figsize=PLOT_STYLE['figure_size'])
        ax.set_aspect('equal')
        ax.grid(True, alpha=PLOT_STYLE['grid_alpha'])
        ax.axhline(y=0, color=get_color('axis'), linewidth=1)
        ax.axvline(x=0, color=get_color('axis'), linewidth=1)
        ax.set_xlim(DEFAULT_RANGE['2d'])
        ax.set_ylim(DEFAULT_RANGE['2d'])
        ax.set_xlabel('x')
        ax.set_ylabel('y')
        return fig, ax

    def _setup_3d_plot(self):
        """设置3D绘图"""
        fig = plt.figure(figsize=PLOT_STYLE['figure_size'])
        ax = fig.add_subplot(111, projection='3d')
        ax.set_xlabel('x')
        ax.set_ylabel('y')
        ax.set_zlabel('z')
        return fig, ax

    def _add_annotations(self, ax, vector, label=None):
        """在向量末端添加标注"""
        if label is None:
            label = 'v'

        text_offset = 0.2
        ax.text(vector[0] + text_offset, vector[1] + text_offset,
               f'${label}$', fontsize=PLOT_STYLE['font_size'])


def main():
    """测试向量可视化"""
    viz = VectorVisualizer(dim=2)

    # 测试单个向量
    print("Testing single vector...")
    viz.plot_single_vector([3, 2], title="Single Vector")

    # 测试向量加法
    print("Testing vector addition...")
    viz.plot_vector_addition([2, 1], [1, 3], title="Vector Addition")

    # 测试数乘
    print("Testing scalar multiplication...")
    viz.plot_scalar_multiplication([2, 1], 2, title="Scalar Multiplication")

    # 测试动画
    print("Testing animation...")
    viz.animate_scalar_multiplication([2, 1], max_scalar=3, steps=60)


if __name__ == "__main__":
    main()
