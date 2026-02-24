"""
向量积可视化模块 - 实现点积和叉积的几何可视化
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
from matplotlib.animation import FuncAnimation
from mpl_toolkits.mplot3d import Axes3D
from .config import (
    setup_plot_style, get_color, plot_vector_2d, plot_vector_3d,
    DEFAULT_RANGE, PLOT_STYLE, COLORS
)


class ProductVisualizer:
    """向量积可视化类"""

    def __init__(self, dim=2):
        """
        初始化向量积可视化器

        Args:
            dim: 维度 (2 或 3)
        """
        self.dim = dim
        setup_plot_style()

    def plot_dot_product(self, v1, v2, title="Dot Product Visualization", show=True):
        """
        可视化点积的几何意义

        Args:
            v1: 第一个向量
            v2: 第二个向量
            title: 图表标题
            show: 是否显示图表
        """
        v1 = np.array(v1)
        v2 = np.array(v2)
        dot_product = np.dot(v1, v2)

        if self.dim == 2:
            fig, ax = self._setup_2d_plot()

            # 绘制向量
            plot_vector_2d(ax, v1, get_color('vector_1'), label=f'$\\vec{{v_1}}$')
            plot_vector_2d(ax, v2, get_color('vector_2'), label=f'$\\vec{{v_2}}$')

            # 计算v1在v2上的投影
            if np.linalg.norm(v2) > 0:
                proj_length = np.dot(v1, v2) / np.linalg.norm(v2)
                v2_unit = v2 / np.linalg.norm(v2)
                projection = proj_length * v2_unit

                # 绘制投影
                ax.arrow(v1[0], v1[1], projection[0] - v1[0], projection[1] - v1[1],
                        head_width=PLOT_STYLE['head_width'],
                        head_length=PLOT_STYLE['head_length'],
                        fc=get_color('projection'), ec=get_color('projection'),
                        width=PLOT_STYLE['arrow_width'] * 0.5,
                        length_includes_head=True,
                        linestyle=':', label='Projection')

                # 绘制从v1终点到v2的垂线
                ax.plot([v1[0], projection[0]], [v1[1], projection[1]],
                       '--', color=get_color('projection'), alpha=0.5)

                # 绘制v2的单位向量延长线（到投影点）
                if np.linalg.norm(projection) > 0:
                    ax.plot([0, projection[0]], [0, projection[1]],
                           '-', color=get_color('vector_2'), alpha=0.3)

            # 计算角度
            if np.linalg.norm(v1) > 0 and np.linalg.norm(v2) > 0:
                angle = np.arccos(np.clip(np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2)), -1, 1))
                angle_deg = np.degrees(angle)

                # 绘制角度弧线
                radius = min(np.linalg.norm(v1), np.linalg.norm(v2)) * 0.3
                if angle > 0:
                    angle1 = np.degrees(np.arctan2(v1[1], v1[0]))
                    angle2 = np.degrees(np.arctan2(v2[1], v2[0]))

                    # 确保弧线正确
                    if angle2 > angle1 and (angle2 - angle1) > 180:
                        angle2 -= 360
                    elif angle1 > angle2 and (angle1 - angle2) > 180:
                        angle1 -= 360

                    arc = Arc((0, 0), radius * 2, radius * 2,
                            angle=0, theta1=min(angle1, angle2), theta2=max(angle1, angle2),
                            color=get_color('text'), linewidth=2)
                    ax.add_patch(arc)

                    # 角度标注
                    mid_angle = np.radians((angle1 + angle2) / 2)
                    ax.text(radius * 1.5 * np.cos(mid_angle), radius * 1.5 * np.sin(mid_angle),
                           f'{angle_deg:.1f}°', fontsize=PLOT_STYLE['font_size'])

            # 添加公式和结果
            formula_text = (
                f'$\\vec{{v_1}} \\cdot \\vec{{v_2}} = {dot_product:.2f}$\n'
                f'$|\\vec{{v_1}}||\\vec{{v_2}}|\\cos(\\theta) = '
                f'{np.linalg.norm(v1):.2f} \\cdot {np.linalg.norm(v2):.2f} \\cdot \\cos({angle_deg:.1f}°)$'
            )

            ax.text(0.02, 0.98, formula_text,
                   transform=ax.transAxes, fontsize=11, verticalalignment='top',
                   bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

            ax.legend(loc='lower right')

        else:
            fig = plt.figure(figsize=PLOT_STYLE['figure_size'])
            ax = fig.add_subplot(111, projection='3d')

            plot_vector_3d(ax, v1, get_color('vector_1'), label=f'$\\vec{{v_1}}$')
            plot_vector_3d(ax, v2, get_color('vector_2'), label=f'$\\vec{{v_2}}$')

            ax.text(0.02, 0.98, f'$\\vec{{v_1}} \\cdot \\vec{{v_2}} = {dot_product:.2f}$',
                   transform=ax.transAxes, fontsize=11, verticalalignment='top',
                   bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

        ax.set_title(title)
        if show:
            plt.show()

        return fig, ax

    def plot_cross_product(self, v1, v2, title="Cross Product Visualization", show=True):
        """
        可视化叉积的几何意义（仅3D）

        Args:
            v1: 第一个向量 (3D)
            v2: 第二个向量 (3D)
            title: 图表标题
            show: 是否显示图表
        """
        v1 = np.array(v1)
        v2 = np.array(v2)

        if len(v1) != 3 or len(v2) != 3:
            raise ValueError("Cross product requires 3D vectors")

        cross_product = np.cross(v1, v2)

        fig = plt.figure(figsize=PLOT_STYLE['figure_size'])
        ax = fig.add_subplot(111, projection='3d')

        # 绘制原始向量
        plot_vector_3d(ax, v1, get_color('vector_1'), label='$\\vec{v_1}$')
        plot_vector_3d(ax, v2, get_color('vector_2'), label='$\\vec{v_2}$')

        # 绘制叉积结果
        plot_vector_3d(ax, cross_product, get_color('result'),
                      label=f'$\\vec{{v_1}} \\times \\vec{{v_2}} = ({cross_product[0]:.1f}, {cross_product[1]:.1f}, {cross_product[2]:.1f})$')

        # 绘制平行四边形（由v1和v2张成的平面）
        parallelogram_x = [0, v1[0], v1[0] + v2[0], v2[0], 0]
        parallelogram_y = [0, v1[1], v1[1] + v2[1], v2[1], 0]
        parallelogram_z = [0, v1[2], v1[2] + v2[2], v2[2], 0]

        ax.plot(parallelogram_x, parallelogram_y, parallelogram_z,
               color=get_color('grid'), alpha=0.3, linewidth=2)

        # 计算面积
        area = np.linalg.norm(cross_product)

        # 添加公式和结果
        formula_text = (
            f'$\\vec{{v_1}} \\times \\vec{{v_2}} = ({cross_product[0]:.2f}, {cross_product[1]:.2f}, {cross_product[2]:.2f})$\n'
            f'$|\\vec{{v_1}} \\times \\vec{{v_2}}| = {area:.2f}$ (Area of parallelogram)'
        )

        ax.text2D(0.02, 0.98, formula_text, transform=ax.transAxes,
                 fontsize=10, verticalalignment='top',
                 bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

        ax.set_title(title)
        ax.legend()

        # 调整视角以更好地显示叉积
        ax.view_init(elev=20, azim=45)

        if show:
            plt.show()

        return fig, ax

    def animate_dot_product_angle(self, v1, v2=None, frames=60, show=True):
        """
        动画展示点积随角度变化

        Args:
            v1: 第一个向量
            v2: 第二个向量（如果为None，则旋转v1）
            frames: 动画帧数
            show: 是否显示动画
        """
        v1 = np.array(v1)
        if v2 is None:
            v2 = np.array([2, 0])  # 固定向量

        v2 = np.array(v2)

        fig, ax = self._setup_2d_plot()

        # 用于存储箭头对象
        arrows = [None, None, None]
        proj_line = None
        angle_text = None
        result_text = None

        def update(frame):
            nonlocal arrows, proj_line, angle_text, result_text

            # 旋转v1
            angle = 2 * np.pi * frame / frames
            rotation_matrix = np.array([
                [np.cos(angle), -np.sin(angle)],
                [np.sin(angle), np.cos(angle)]
            ])
            rotated_v1 = rotation_matrix @ v1

            # 移除旧的箭头
            for arrow in arrows:
                if arrow is not None:
                    arrow.remove()

            # 绘制新向量
            arrows[0] = ax.arrow(0, 0, v2[0], v2[1],
                               head_width=PLOT_STYLE['head_width'],
                               head_length=PLOT_STYLE['head_length'],
                               fc=get_color('vector_2'), ec=get_color('vector_2'),
                               width=PLOT_STYLE['arrow_width'],
                               length_includes_head=True)

            arrows[1] = ax.arrow(0, 0, rotated_v1[0], rotated_v1[1],
                               head_width=PLOT_STYLE['head_width'],
                               head_length=PLOT_STYLE['head_length'],
                               fc=get_color('vector_1'), ec=get_color('vector_1'),
                               width=PLOT_STYLE['arrow_width'],
                               length_includes_head=True)

            # 计算投影
            dot_product = np.dot(rotated_v1, v2)
            if np.linalg.norm(v2) > 0:
                proj_length = dot_product / np.linalg.norm(v2)
                v2_unit = v2 / np.linalg.norm(v2)
                projection = proj_length * v2_unit

                arrows[2] = ax.arrow(rotated_v1[0], rotated_v1[1],
                                   projection[0] - rotated_v1[0],
                                   projection[1] - rotated_v1[1],
                                   head_width=PLOT_STYLE['head_width'],
                                   head_length=PLOT_STYLE['head_length'],
                                   fc=get_color('projection'),
                                   ec=get_color('projection'),
                                   width=PLOT_STYLE['arrow_width'] * 0.5,
                                   length_includes_head=True,
                                   linestyle=':')

            # 计算角度
            if np.linalg.norm(rotated_v1) > 0 and np.linalg.norm(v2) > 0:
                angle_deg = np.degrees(np.arccos(np.clip(
                    np.dot(rotated_v1, v2) / (np.linalg.norm(rotated_v1) * np.linalg.norm(v2)),
                    -1, 1
                )))

            # 更新文本
            ax.set_title(f'Dot Product: {dot_product:.2f}, Angle: {angle_deg:.1f}°')

        ani = FuncAnimation(fig, update, frames=frames, interval=50, blit=False)

        if show:
            plt.show()

        return ani

    def plot_triple_product(self, v1, v2, v3, title="Scalar Triple Product", show=True):
        """
        可视化标量三重积：v1 · (v2 × v3)

        Args:
            v1, v2, v3: 3D向量
            title: 图表标题
            show: 是否显示图表
        """
        v1 = np.array(v1)
        v2 = np.array(v2)
        v3 = np.array(v3)

        if any(len(v) != 3 for v in [v1, v2, v3]):
            raise ValueError("Triple product requires 3D vectors")

        cross_v2_v3 = np.cross(v2, v3)
        triple_product = np.dot(v1, cross_v2_v3)

        fig = plt.figure(figsize=PLOT_STYLE['figure_size'])
        ax = fig.add_subplot(111, projection='3d')

        # 绘制v2和v3
        plot_vector_3d(ax, v2, get_color('vector_2'), label='$\\vec{v_2}$')
        plot_vector_3d(ax, v3, get_color('vector_3'), label='$\\vec{v_3}$')

        # 绘制叉积结果
        plot_vector_3d(ax, cross_v2_v3, get_color('projection'),
                      label='$\\vec{v_2} \\times \\vec{v_3}$')

        # 绘制v1
        plot_vector_3d(ax, v1, get_color('vector_1'), label='$\\vec{v_1}$')

        # 绘制平行六面体的边框
        parallelepiped = [
            [0, v2[0], v2[0]+v3[0], v3[0], 0],
            [0, v2[1], v2[1]+v3[1], v3[1], 0],
            [0, v2[2], v2[2]+v3[2], v3[2], 0],
        ]
        ax.plot(parallelepiped[0], parallelepiped[1], parallelepiped[2],
               color=get_color('grid'), alpha=0.3, linewidth=1)

        # 添加结果文本
        result_text = (
            f'$\\vec{{v_1}} \\cdot (\\vec{{v_2}} \\times \\vec{{v_3}}) = {triple_product:.2f}$\n'
            f'$|\\vec{{v_1}} \\cdot (\\vec{{v_2}} \\times \\vec{{v_3}})| = {abs(triple_product):.2f}$\n'
            f'(Volume of parallelepiped)'
        )

        ax.text2D(0.02, 0.98, result_text, transform=ax.transAxes,
                 fontsize=9, verticalalignment='top',
                 bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

        ax.set_title(title)
        ax.legend()
        ax.view_init(elev=20, azim=45)

        if show:
            plt.show()

        return fig, ax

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


def main():
    """测试向量积可视化"""
    viz_2d = ProductVisualizer(dim=2)
    viz_3d = ProductVisualizer(dim=3)

    # 测试2D点积
    print("Testing 2D dot product...")
    viz_2d.plot_dot_product([3, 1], [2, 2])

    # 测试3D叉积
    print("Testing 3D cross product...")
    viz_3d.plot_cross_product([1, 0, 0], [0, 1, 0])

    # 测试三重积
    print("Testing triple product...")
    viz_3d.plot_triple_product([1, 1, 1], [1, 0, 0], [0, 1, 0])

    # 测试点积动画
    print("Testing dot product animation...")
    viz_2d.animate_dot_product_angle([2, 1], [2, 0], frames=60)


if __name__ == "__main__":
    main()
