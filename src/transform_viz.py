"""
线性变换可视化模块 - 实现矩阵变换的几何可视化
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from .config import (
    setup_plot_style, get_color, plot_vector_2d,
    setup_2d_grid, DEFAULT_RANGE, PLOT_STYLE, COLORS, GRID_DENSITY
)


class LinearTransformVisualizer:
    """线性变换可视化类"""

    def __init__(self):
        """初始化线性变换可视化器"""
        setup_plot_style()

    def plot_basis_vectors(self, matrix, title="Basis Vectors Transformation", show=True):
        """
        绘制基向量在变换前后的对比

        Args:
            matrix: 变换矩阵 (2x2)
            title: 图表标题
            show: 是否显示图表
        """
        matrix = np.array(matrix)
        if matrix.shape != (2, 2):
            raise ValueError("Matrix must be 2x2")

        fig, ax = self._setup_2d_plot()

        # 原始基向量
        i_hat = np.array([1, 0])
        j_hat = np.array([0, 1])

        # 变换后的基向量
        transformed_i = matrix @ i_hat
        transformed_j = matrix @ j_hat

        # 绘制原始基向量（虚线）
        ax.arrow(0, 0, i_hat[0], i_hat[1],
                head_width=PLOT_STYLE['head_width'],
                head_length=PLOT_STYLE['head_length'],
                fc=get_color('vector_1'), ec=get_color('vector_1'),
                width=PLOT_STYLE['arrow_width'],
                length_includes_head=True, linestyle='--', alpha=0.3)

        ax.arrow(0, 0, j_hat[0], j_hat[1],
                head_width=PLOT_STYLE['head_width'],
                head_length=PLOT_STYLE['head_length'],
                fc=get_color('vector_2'), ec=get_color('vector_2'),
                width=PLOT_STYLE['arrow_width'],
                length_includes_head=True, linestyle='--', alpha=0.3)

        # 绘制变换后的基向量（实线）
        ax.arrow(0, 0, transformed_i[0], transformed_i[1],
                head_width=PLOT_STYLE['head_width'],
                head_length=PLOT_STYLE['head_length'],
                fc=get_color('vector_1'), ec=get_color('vector_1'),
                width=PLOT_STYLE['arrow_width'],
                length_includes_head=True, label=r'$\hat{i}^\prime$')

        ax.arrow(0, 0, transformed_j[0], transformed_j[1],
                head_width=PLOT_STYLE['head_width'],
                head_length=PLOT_STYLE['head_length'],
                fc=get_color('vector_2'), ec=get_color('vector_2'),
                width=PLOT_STYLE['arrow_width'],
                length_includes_head=True, label=r'$\hat{j}^\prime$')

        # 添加矩阵标注 - using plain text to avoid LaTeX parsing issues
        matrix_text = f'A = [{matrix[0,0]:.2f}, {matrix[0,1]:.2f}]\n[{matrix[1,0]:.2f}, {matrix[1,1]:.2f}]'
        ax.text(0.02, 0.98, matrix_text,
               transform=ax.transAxes, fontsize=12, verticalalignment='top',
               bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

        ax.set_title(title)
        ax.legend(loc='upper right')

        if show:
            plt.show()
        return fig, ax

    def plot_grid_transformation(self, matrix, title="Grid Transformation", show=True):
        """
        可视化网格的变换（类似3Blue1brown的风格）

        Args:
            matrix: 变换矩阵 (2x2)
            title: 图表标题
            show: 是否显示图表
        """
        matrix = np.array(matrix)
        if matrix.shape != (2, 2):
            raise ValueError("Matrix must be 2x2")

        fig, axes = plt.subplots(1, 2, figsize=(16, 6))

        # 设置网格密度 - use 11 for nice 1.0 spacing
        density = 11

        # 原始网格
        ax1 = self._setup_2d_plot_on_axis(axes[0])
        X, Y = self._draw_grid(ax1, density=density)
        axes[0].set_title("Original Grid", fontsize=PLOT_STYLE['title_font_size'])

        # 变换后的网格 - 先绘制，再应用变换
        # 创建相同的网格点并应用变换
        x_range = DEFAULT_RANGE['2d']
        x = np.linspace(x_range[0], x_range[1], density)
        y = np.linspace(x_range[0], x_range[1], density)
        X_base, Y_base = np.meshgrid(x, y)

        # 应用变换到网格点
        transformed_points = matrix @ np.vstack([X_base.ravel(), Y_base.ravel()])
        X_transformed = transformed_points[0, :].reshape(X_base.shape)
        Y_transformed = transformed_points[1, :].reshape(Y_base.shape)

        # 绘制变换后的网格（使用相同的绘制逻辑）
        for i in range(density):
            axes[1].plot(X_transformed[i, :], Y_transformed[i, :],
                    color=COLORS['grid'], alpha=PLOT_STYLE['grid_alpha'], linewidth=0.8)
        for j in range(density):
            axes[1].plot(X_transformed[:, j], Y_transformed[:, j],
                    color=COLORS['grid'], alpha=PLOT_STYLE['grid_alpha'], linewidth=0.8)

        # 设置第二个子图的样式（与第一个相同）
        # Note: No ax.grid() call here - we draw custom grid lines above
        axes[1].set_aspect('equal')
        # axes[1].grid(True, alpha=PLOT_STYLE['grid_alpha'])
        axes[1].axhline(y=0, color=get_color('axis'), linewidth=1)
        axes[1].axvline(x=0, color=get_color('axis'), linewidth=1)
        axes[1].set_xlabel('x')
        axes[1].set_ylabel('y')

        # 绘制变换后的基向量
        i_hat = np.array([1, 0])
        j_hat = np.array([0, 1])
        transformed_i = matrix @ i_hat
        transformed_j = matrix @ j_hat

        plot_vector_2d(axes[1], transformed_i, get_color('vector_1'), label=r'$\hat{i}^\prime$')
        plot_vector_2d(axes[1], transformed_j, get_color('vector_2'), label=r'$\hat{j}^\prime$')

        axes[1].set_title("Transformed Grid", fontsize=PLOT_STYLE['title_font_size'])
        axes[1].legend()

        # 自动调整第二个子图的坐标范围
        # Note: No need to call grid() here since we draw custom grid lines
        x_min, x_max = X_transformed.min(), X_transformed.max()
        y_min, y_max = Y_transformed.min(), Y_transformed.max()

        # Use default limits if transformed bounds don't exceed them significantly
        # This handles identity matrix and rotations within the same bounds
        default_xlim, default_ylim = DEFAULT_RANGE['2d'], DEFAULT_RANGE['2d']
        x_within_bounds = (x_min >= default_xlim[0] and x_max <= default_xlim[1])
        y_within_bounds = (y_min >= default_ylim[0] and y_max <= default_ylim[1])

        # For identity matrix (or very close to it), use same limits as original
        # Also use original limits if transformed grid fits within original bounds
        is_identity = np.allclose(matrix, np.eye(2), atol=1e-10)

        if is_identity or (x_within_bounds and y_within_bounds):
            # Use the same limits as the original grid
            axes[1].set_xlim(DEFAULT_RANGE['2d'])
            axes[1].set_ylim(DEFAULT_RANGE['2d'])
        else:
            # For non-identity matrices, add padding to ensure all points are visible
            padding = 0.5
            axes[1].set_xlim(x_min - padding, x_max + padding)
            axes[1].set_ylim(y_min - padding, y_max + padding)

        fig.suptitle(title, fontsize=PLOT_STYLE['title_font_size'] + 2)

        if show:
            plt.tight_layout()
            plt.show()
        return fig, axes

    def animate_transformation(self, matrix, frames=60, interval=50, show=True):
        """
        动画展示线性变换过程

        Args:
            matrix: 目标变换矩阵 (2x2)
            frames: 动画帧数
            interval: 帧间隔（毫秒）
            show: 是否显示动画
        """
        matrix = np.array(matrix)
        if matrix.shape != (2, 2):
            raise ValueError("Matrix must be 2x2")

        fig, ax = self._setup_2d_plot()

        # 创建动画的初始状态
        density = 11
        X_orig, Y_orig = self._draw_grid(ax, density=density)

        # 网格线的引用（用于更新）
        grid_lines = []
        for i in range(density):
            line1, = ax.plot(X_orig[i, :], Y_orig[i, :],
                           color=COLORS['grid'], alpha=PLOT_STYLE['grid_alpha'])
            grid_lines.append(line1)
        for j in range(density):
            line2, = ax.plot(X_orig[:, j], Y_orig[:, j],
                           color=COLORS['grid'], alpha=PLOT_STYLE['grid_alpha'])
            grid_lines.append(line2)

        # 基向量
        i_hat = np.array([1, 0])
        j_hat = np.array([0, 1])

        # 变换后的基向量（最终状态）
        final_i = matrix @ i_hat
        final_j = matrix @ j_hat

        # 用于存储当前箭头对象
        arrows = [None, None]

        def update(frame):
            # 计算当前进度（使用缓动函数）
            t = frame / (frames - 1)
            # easeInOutQuad缓动函数
            if t < 0.5:
                t = 2 * t * t
            else:
                t = 1 - pow(-2 * t + 2, 2) / 2

            # 当前变换矩阵（从单位矩阵到目标矩阵的插值）
            current_matrix = (1 - t) * np.eye(2) + t * matrix

            # 更新网格
            transformed_points = current_matrix @ np.vstack([X_orig.ravel(), Y_orig.ravel()])
            X_transformed = transformed_points[0, :].reshape(X_orig.shape)
            Y_transformed = transformed_points[1, :].reshape(Y_orig.shape)

            line_idx = 0
            for i in range(density):
                grid_lines[line_idx].set_data(X_transformed[i, :], Y_transformed[i, :])
                line_idx += 1
            for j in range(density):
                grid_lines[line_idx].set_data(X_transformed[:, j], Y_transformed[:, j])
                line_idx += 1

            # 移除旧的箭头
            for arrow in arrows:
                if arrow is not None:
                    arrow.remove()

            # 绘制新的基向量
            current_i = current_matrix @ i_hat
            current_j = current_matrix @ j_hat

            arrows[0] = ax.arrow(0, 0, current_i[0], current_i[1],
                                head_width=PLOT_STYLE['head_width'],
                                head_length=PLOT_STYLE['head_length'],
                                fc=get_color('vector_1'), ec=get_color('vector_1'),
                                width=PLOT_STYLE['arrow_width'],
                                length_includes_head=True)

            arrows[1] = ax.arrow(0, 0, current_j[0], current_j[1],
                                head_width=PLOT_STYLE['head_width'],
                                head_length=PLOT_STYLE['head_length'],
                                fc=get_color('vector_2'), ec=get_color('vector_2'),
                                width=PLOT_STYLE['arrow_width'],
                                length_includes_head=True)

            ax.set_title(f'Linear Transformation: t = {t:.2f}')

            return grid_lines + arrows

        ani = FuncAnimation(fig, update, frames=frames, interval=interval, blit=False)

        if show:
            plt.show()

        return ani

    def plot_determinant(self, matrix, title="Determinant Visualization", show=True):
        """
        可视化行列式的几何意义（面积缩放）

        Args:
            matrix: 变换矩阵 (2x2)
            title: 图表标题
            show: 是否显示图表
        """
        matrix = np.array(matrix)
        if matrix.shape != (2, 2):
            raise ValueError("Matrix must be 2x2")

        det = np.linalg.det(matrix)
        fig, axes = plt.subplots(1, 2, figsize=(16, 6))

        # 原始单位正方形
        ax1 = self._setup_2d_plot_on_axis(axes[0])
        square_orig = np.array([[0, 1, 1, 0, 0], [0, 0, 1, 1, 0]])
        ax1.fill(square_orig[0], square_orig[1],
                color=get_color('vector_1'), alpha=0.3, label='Unit Square')

        # 变换后的平行四边形
        ax2 = self._setup_2d_plot_on_axis(axes[1])
        square_transformed = matrix @ square_orig
        ax2.fill(square_transformed[0], square_transformed[1],
                color=get_color('result'), alpha=0.3, label='Transformed')

        # 绘制基向量
        plot_vector_2d(ax1, np.array([1, 0]), get_color('vector_1'), alpha=0.5)
        plot_vector_2d(ax1, np.array([0, 1]), get_color('vector_2'), alpha=0.5)

        plot_vector_2d(ax2, matrix @ np.array([1, 0]), get_color('vector_1'))
        plot_vector_2d(ax2, matrix @ np.array([0, 1]), get_color('vector_2'))

        axes[0].set_title(f"Original (Area = 1.0)")
        axes[1].set_title(f"Transformed (Area = |{det:.2f}|)")

        fig.suptitle(title, fontsize=PLOT_STYLE['title_font_size'] + 2)

        if show:
            plt.tight_layout()
            plt.show()
        return fig, axes

    def plot_common_transforms(self, title="Common Linear Transformations", show=True):
        """
        可视化常见线性变换

        Args:
            title: 图表标题
            show: 是否显示图表
        """
        transforms = {
            'Rotation 90°': np.array([[0, -1], [1, 0]]),
            'Shear': np.array([[1, 1], [0, 1]]),
            'Scaling': np.array([[2, 0], [0, 0.5]]),
            'Reflection': np.array([[-1, 0], [0, 1]]),
        }

        fig, axes = plt.subplots(2, 4, figsize=(20, 10))
        axes = axes.flatten()

        density = 11

        for idx, (name, matrix) in enumerate(transforms.items()):
            # 原始网格
            ax_orig = axes[idx * 2]
            self._setup_2d_plot_on_axis(ax_orig)
            X, Y = self._draw_grid(ax_orig, density=density)
            ax_orig.set_title(f"Original")

            # 变换后的网格
            ax_transformed = axes[idx * 2 + 1]
            self._setup_2d_plot_on_axis(ax_transformed)

            # 使用相同的网格点进行变换
            x_range = DEFAULT_RANGE['2d']
            x = np.linspace(x_range[0], x_range[1], density)
            y = np.linspace(x_range[0], x_range[1], density)
            X_base, Y_base = np.meshgrid(x, y)

            transformed_points = matrix @ np.vstack([X_base.ravel(), Y_base.ravel()])
            X_transformed = transformed_points[0, :].reshape(X_base.shape)
            Y_transformed = transformed_points[1, :].reshape(Y_base.shape)

            # 绘制变换后的网格
            for i in range(density):
                ax_transformed.plot(X_transformed[i, :], Y_transformed[i, :],
                       color=COLORS['grid'], alpha=PLOT_STYLE['grid_alpha'], linewidth=0.8)
            for j in range(density):
                ax_transformed.plot(X_transformed[:, j], Y_transformed[:, j],
                       color=COLORS['grid'], alpha=PLOT_STYLE['grid_alpha'], linewidth=0.8)

            # 设置坐标范围
            x_min, x_max = X_transformed.min(), X_transformed.max()
            y_min, y_max = Y_transformed.min(), Y_transformed.max()

            # Use default limits if transformed bounds don't exceed them significantly
            default_xlim, default_ylim = DEFAULT_RANGE['2d'], DEFAULT_RANGE['2d']
            x_within_bounds = (x_min >= default_xlim[0] and x_max <= default_xlim[1])
            y_within_bounds = (y_min >= default_ylim[0] and y_max <= default_ylim[1])

            # For identity matrix, use default limits to ensure alignment
            # Also use original limits if transformed grid fits within original bounds
            is_identity = np.allclose(matrix, np.eye(2), atol=1e-10)

            if is_identity or (x_within_bounds and y_within_bounds):
                ax_transformed.set_xlim(DEFAULT_RANGE['2d'])
                ax_transformed.set_ylim(DEFAULT_RANGE['2d'])
            else:
                padding = 0.5
                ax_transformed.set_xlim(x_min - padding, x_max + padding)
                ax_transformed.set_ylim(y_min - padding, y_max + padding)

            ax_transformed.set_title(name)

        fig.suptitle(title, fontsize=PLOT_STYLE['title_font_size'] + 2)

        if show:
            plt.tight_layout()
            plt.show()
        return fig, axes

    def _setup_2d_plot(self):
        """设置2D绘图"""
        fig, ax = plt.subplots(figsize=PLOT_STYLE['figure_size'])
        self._setup_2d_plot_on_axis(ax)
        return fig, ax

    def _setup_2d_plot_on_axis(self, ax):
        """在现有坐标轴上设置2D绘图样式"""
        ax.set_aspect('equal')
        # Remove automatic grid - we draw custom grid in _draw_grid()
        # ax.grid(True, alpha=PLOT_STYLE['grid_alpha'])
        ax.axhline(y=0, color=get_color('axis'), linewidth=1)
        ax.axvline(x=0, color=get_color('axis'), linewidth=1)
        ax.set_xlim(DEFAULT_RANGE['2d'])
        ax.set_ylim(DEFAULT_RANGE['2d'])
        ax.set_xlabel('x')
        ax.set_ylabel('y')
        return ax

    def _draw_grid(self, ax, density=None):
        """绘制网格"""
        if density is None:
            density = GRID_DENSITY['2d']
        x_range = DEFAULT_RANGE['2d']
        x = np.linspace(x_range[0], x_range[1], density)
        y = np.linspace(x_range[0], x_range[1], density)
        X, Y = np.meshgrid(x, y)

        for i in range(density):
            ax.plot(X[i, :], Y[i, :], color=COLORS['grid'],
                   alpha=PLOT_STYLE['grid_alpha'], linewidth=0.8)
        for j in range(density):
            ax.plot(X[:, j], Y[:, j], color=COLORS['grid'],
                   alpha=PLOT_STYLE['grid_alpha'], linewidth=0.8)

        return X, Y

    def _draw_transformed_grid(self, ax, matrix, density=None):
        """绘制变换后的网格"""
        if density is None:
            density = GRID_DENSITY['2d']
        x_range = DEFAULT_RANGE['2d']
        x = np.linspace(x_range[0], x_range[1], density)
        y = np.linspace(x_range[0], x_range[1], density)
        X, Y = np.meshgrid(x, y)

        transformed_points = matrix @ np.vstack([X.ravel(), Y.ravel()])
        X_transformed = transformed_points[0, :].reshape(X.shape)
        Y_transformed = transformed_points[1, :].reshape(Y.shape)

        # 绘制变换后的网格线（与_draw_grid相同的线宽和样式）
        for i in range(density):
            ax.plot(X_transformed[i, :], Y_transformed[i, :],
                   color=COLORS['grid'], alpha=PLOT_STYLE['grid_alpha'], linewidth=0.8)
        for j in range(density):
            ax.plot(X_transformed[:, j], Y_transformed[:, j],
                   color=COLORS['grid'], alpha=PLOT_STYLE['grid_alpha'], linewidth=0.8)

        # 自动调整坐标范围
        x_min, x_max = X_transformed.min(), X_transformed.max()
        y_min, y_max = Y_transformed.min(), Y_transformed.max()

        # Use default limits if transformed bounds don't exceed them significantly
        default_xlim, default_ylim = DEFAULT_RANGE['2d'], DEFAULT_RANGE['2d']
        x_within_bounds = (x_min >= default_xlim[0] and x_max <= default_xlim[1])
        y_within_bounds = (y_min >= default_ylim[0] and y_max <= default_ylim[1])

        # For identity matrix, use default limits to ensure alignment
        # Also use original limits if transformed grid fits within original bounds
        is_identity = np.allclose(matrix, np.eye(2), atol=1e-10)

        if is_identity or (x_within_bounds and y_within_bounds):
            ax.set_xlim(DEFAULT_RANGE['2d'])
            ax.set_ylim(DEFAULT_RANGE['2d'])
        else:
            padding = 0.5
            ax.set_xlim(x_min - padding, x_max + padding)
            ax.set_ylim(y_min - padding, y_max + padding)

        return X_transformed, Y_transformed


def main():
    """测试线性变换可视化"""
    viz = LinearTransformVisualizer()

    # 测试基向量变换
    print("Testing basis vectors transformation...")
    viz.plot_basis_vectors([[2, 1], [0, 2]])

    # 测试网格变换
    print("Testing grid transformation...")
    viz.plot_grid_transformation([[2, 1], [0, 2]])

    # 测试行列式
    print("Testing determinant visualization...")
    viz.plot_determinant([[2, 1], [0, 2]])

    # 测试常见变换
    print("Testing common transformations...")
    viz.plot_common_transforms()

    # 测试动画
    print("Testing transformation animation...")
    viz.animate_transformation([[2, 1], [0, 2]], frames=60)


if __name__ == "__main__":
    main()
