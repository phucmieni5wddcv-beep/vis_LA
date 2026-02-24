#!/usr/bin/env python3
"""
Linear Algebra Visualization - Web Application

一个交互式的Web线性代数可视化工具, 类似3Blue1Brown风格。
支持前端实时修改向量和矩阵值，控制动画播放。
"""

import os
import io
import base64
import json
import numpy as np
from flask import Flask, render_template, request, jsonify, send_from_directory
from matplotlib.figure import Figure
from matplotlib.backends.backend_agg import FigureCanvasAgg

# Set non-interactive backend to prevent GUI window crashes
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# Disable plot showing for web app
from src.config import SHOW_PLOTS, GRID_DENSITY, DEFAULT_RANGE, PLOT_STYLE, COLORS, setup_plot_style
import src.config
src.config.SHOW_PLOTS = False

from src.vector_viz import VectorVisualizer
from src.transform_viz import LinearTransformVisualizer
from src.product_viz import ProductVisualizer
from src.utils import parse_vector_input, parse_matrix_input


app = Flask(__name__, template_folder='templates', static_folder='static')

# 静态文件夹不存在时创建
os.makedirs('templates', exist_ok=True)
os.makedirs('static/css', exist_ok=True)
os.makedirs('static/js', exist_ok=True)


def fig_to_base64(fig):
    """将matplotlib图表转换为base64编码的PNG"""
    buf = io.BytesIO()
    fig.savefig(buf, format='png', bbox_inches='tight', dpi=100)
    buf.seek(0)
    img_str = base64.b64encode(buf.read()).decode('utf-8')
    buf.close()
    return f'data:image/png;base64,{img_str}'


def create_empty_plot(title="Ready"):
    """创建空白占位图"""
    fig = Figure(figsize=(10, 8))
    ax = fig.add_subplot(111)
    ax.set_xlim(-5, 5)
    ax.set_ylim(-5, 5)
    ax.grid(True, alpha=0.3)
    ax.axhline(y=0, color='#666666', linewidth=1)
    ax.axvline(x=0, color='#666666', linewidth=1)
    ax.set_aspect('equal')
    ax.text(0, 0, title, ha='center', va='center', fontsize=20, alpha=0.5)
    return fig


# ==================== API路由 ====================

@app.route('/')
def index():
    """主页"""
    return render_template('index.html')


@app.route('/api/plot', methods=['POST'])
def plot():
    """生成可视化图表的API"""
    data = request.json
    operation = data.get('operation', 'single_vector')
    dim = data.get('dim', 2)

    try:
        fig = None
        result_data = {}

        if operation == 'single_vector':
            viz = VectorVisualizer(dim=dim)
            vector = parse_vector_input(data.get('vector', '[2, 1]'), dim=dim)
            fig, _ = viz.plot_single_vector(vector, show=False)

        elif operation == 'vector_addition':
            viz = VectorVisualizer(dim=dim)
            v1 = parse_vector_input(data.get('v1', '[2, 1]'), dim=dim)
            v2 = parse_vector_input(data.get('v2', '[1, 3]'), dim=dim)
            fig, _ = viz.plot_vector_addition(v1, v2, show=False)
            result_data['result'] = (v1 + v2).tolist()

        elif operation == 'vector_subtraction':
            viz = VectorVisualizer(dim=dim)
            v1 = parse_vector_input(data.get('v1', '[3, 2]'), dim=dim)
            v2 = parse_vector_input(data.get('v2', '[1, 1]'), dim=dim)
            fig, _ = viz.plot_vector_subtraction(v1, v2, show=False)
            result_data['result'] = (v1 - v2).tolist()

        elif operation == 'scalar_multiplication':
            viz = VectorVisualizer(dim=dim)
            vector = parse_vector_input(data.get('vector', '[2, 1]'), dim=dim)
            scalar = float(data.get('scalar', 2))
            fig, _ = viz.plot_scalar_multiplication(vector, scalar, show=False)
            result_data['result'] = (scalar * np.array(vector)).tolist()

        elif operation == 'dot_product':
            viz = ProductVisualizer(dim=dim)
            v1 = parse_vector_input(data.get('v1', '[3, 1]'), dim=dim)
            v2 = parse_vector_input(data.get('v2', '[2, 2]'), dim=dim)
            fig, _ = viz.plot_dot_product(v1, v2, show=False)
            result_data['result'] = float(np.dot(v1, v2))

        elif operation == 'cross_product':
            viz = ProductVisualizer(dim=3)
            v1 = parse_vector_input(data.get('v1', '[1, 0, 0]'), dim=3)
            v2 = parse_vector_input(data.get('v2', '[0, 1, 0]'), dim=3)
            fig, _ = viz.plot_cross_product(v1, v2, show=False)
            result = np.cross(v1, v2)
            result_data['result'] = result.tolist()
            result_data['magnitude'] = float(np.linalg.norm(result))

        elif operation == 'basis_vectors':
            viz = LinearTransformVisualizer()
            matrix = parse_matrix_input(data.get('matrix', '[[2, 1], [0, 2]]'), 2, 2)
            fig, _ = viz.plot_basis_vectors(matrix, show=False)
            det = np.linalg.det(matrix)
            result_data['determinant'] = float(det)

        elif operation == 'grid_transformation':
            viz = LinearTransformVisualizer()
            matrix = parse_matrix_input(data.get('matrix', '[[2, 1], [0, 2]]'), 2, 2)
            fig, _ = viz.plot_grid_transformation(matrix, show=False)
            det = np.linalg.det(matrix)
            result_data['determinant'] = float(det)

        elif operation == 'determinant':
            viz = LinearTransformVisualizer()
            matrix = parse_matrix_input(data.get('matrix', '[[2, 1], [0, 2]]'), 2, 2)
            fig, _ = viz.plot_determinant(matrix, show=False)
            result_data['determinant'] = float(np.linalg.det(matrix))

        elif operation == 'common_transforms':
            viz = LinearTransformVisualizer()
            fig, _ = viz.plot_common_transforms(show=False)

        else:
            fig = create_empty_plot("Unknown operation")

        if fig:
            img_data = fig_to_base64(fig)
            return jsonify({
                'success': True,
                'image': img_data,
                'result': result_data
            })
        else:
            return jsonify({'success': False, 'error': 'Failed to generate plot'})

    except Exception as e:
        print(f"Error: {e}")
        return jsonify({'success': False, 'error': str(e)})


@app.route('/api/animation', methods=['POST'])
def animation():
    """生成动画帧的API"""
    data = request.json
    operation = data.get('operation', 'transformation')
    frame = int(data.get('frame', 0))
    total_frames = int(data.get('total_frames', 60))

    try:
        fig = None

        if operation == 'transformation':
            viz = LinearTransformVisualizer()
            matrix = parse_matrix_input(data.get('matrix', '[[2, 1], [0, 2]]'), 2, 2)

            # 使用缓动函数计算当前进度
            t = frame / max(1, total_frames - 1)
            if t < 0.5:
                t = 2 * t * t
            else:
                t = 1 - pow(-2 * t + 2, 2) / 2

            # 当前变换矩阵（从单位矩阵到目标矩阵的插值）
            current_matrix = (1 - t) * np.eye(2) + t * matrix

            # 创建图表
            setup_plot_style()

            fig = Figure(figsize=(10, 8))
            ax = fig.add_subplot(111)
            ax.set_xlim(DEFAULT_RANGE['2d'])
            ax.set_ylim(DEFAULT_RANGE['2d'])
            # Removed ax.grid(True) to prevent double grid rendering
            # ax.grid(True, alpha=PLOT_STYLE['grid_alpha'])
            ax.axhline(y=0, color=COLORS['axis'], linewidth=1)
            ax.axvline(x=0, color=COLORS['axis'], linewidth=1)
            ax.set_aspect('equal')

            # 绘制网格
            density = GRID_DENSITY['2d']
            x_range = DEFAULT_RANGE['2d']
            x = np.linspace(x_range[0], x_range[1], density)
            y = np.linspace(x_range[0], x_range[1], density)
            X_orig, Y_orig = np.meshgrid(x, y)

            transformed_points = current_matrix @ np.vstack([X_orig.ravel(), Y_orig.ravel()])
            X_transformed = transformed_points[0, :].reshape(X_orig.shape)
            Y_transformed = transformed_points[1, :].reshape(Y_orig.shape)

            for i in range(density):
                ax.plot(X_transformed[i, :], Y_transformed[i, :],
                       color=COLORS['grid'], alpha=PLOT_STYLE['grid_alpha'], linewidth=0.8)
            for j in range(density):
                ax.plot(X_transformed[:, j], Y_transformed[:, j],
                       color=COLORS['grid'], alpha=PLOT_STYLE['grid_alpha'], linewidth=0.8)

            # 绘制基向量
            i_hat = np.array([1, 0])
            j_hat = np.array([0, 1])
            current_i = current_matrix @ i_hat
            current_j = current_matrix @ j_hat

            ax.arrow(0, 0, current_i[0], current_i[1],
                    head_width=PLOT_STYLE['head_width'],
                    head_length=PLOT_STYLE['head_length'],
                    fc=COLORS['vector_1'], ec=COLORS['vector_1'],
                    width=PLOT_STYLE['arrow_width'],
                    length_includes_head=True)

            ax.arrow(0, 0, current_j[0], current_j[1],
                    head_width=PLOT_STYLE['head_width'],
                    head_length=PLOT_STYLE['head_length'],
                    fc=COLORS['vector_2'], ec=COLORS['vector_2'],
                    width=PLOT_STYLE['arrow_width'],
                    length_includes_head=True)

            ax.set_title(f'Linear Transformation: t = {t:.2f}')

        elif operation == 'scalar_mult':
            viz = VectorVisualizer(dim=2)
            vector = parse_vector_input(data.get('vector', '[2, 1]'), dim=2)
            max_scalar = float(data.get('max_scalar', 2))

            # 计算当前标量值
            scalar = max_scalar * frame / max(1, total_frames - 1)
            result = scalar * np.array(vector)

            # 创建图表
            setup_plot_style()

            fig = Figure(figsize=(10, 8))
            ax = fig.add_subplot(111)
            ax.set_xlim(DEFAULT_RANGE['2d'])
            ax.set_ylim(DEFAULT_RANGE['2d'])
            ax.grid(True, alpha=PLOT_STYLE['grid_alpha'])
            ax.axhline(y=0, color=COLORS['axis'], linewidth=1)
            ax.axvline(x=0, color=COLORS['axis'], linewidth=1)
            ax.set_aspect('equal')

            # 绘制原始向量
            ax.arrow(0, 0, vector[0], vector[1],
                    head_width=PLOT_STYLE['head_width'],
                    head_length=PLOT_STYLE['head_length'],
                    fc=COLORS['vector_1'], ec=COLORS['vector_1'],
                    width=PLOT_STYLE['arrow_width'],
                    length_includes_head=True, alpha=0.5)

            # 绘制缩放后的向量
            ax.arrow(0, 0, result[0], result[1],
                    head_width=PLOT_STYLE['head_width'],
                    head_length=PLOT_STYLE['head_length'],
                    fc=COLORS['result'], ec=COLORS['result'],
                    width=PLOT_STYLE['arrow_width'],
                    length_includes_head=True)

            ax.set_title(f'Scalar Multiplication: {scalar:.2f} x v')

        if fig:
            img_data = fig_to_base64(fig)
            return jsonify({
                'success': True,
                'image': img_data
            })
        else:
            return jsonify({'success': False, 'error': 'Failed to generate animation frame'})

    except Exception as e:
        print(f"Error: {e}")
        return jsonify({'success': False, 'error': str(e)})


@app.route('/api/validate', methods=['POST'])
def validate_input():
    """验证输入的API"""
    data = request.json
    input_type = data.get('type', 'vector')
    value = data.get('value', '')

    try:
        if input_type == 'vector':
            vector = parse_vector_input(value)
            return jsonify({
                'success': True,
                'result': vector.tolist()
            })
        elif input_type == 'matrix':
            rows = data.get('rows', 2)
            cols = data.get('cols', 2)
            matrix = parse_matrix_input(value, rows, cols)
            return jsonify({
                'success': True,
                'result': matrix.tolist()
            })
        elif input_type == 'scalar':
            scalar = float(value)
            return jsonify({
                'success': True,
                'result': scalar
            })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})


@app.route('/api/presets', methods=['GET'])
def get_presets():
    """获取预设值"""
    presets = {
        'vectors': {
            'default': '[2, 1]',
            'unit_x': '[1, 0]',
            'unit_y': '[0, 1]',
            'diagonal': '[2, 2]',
            'negative': '[-2, -1]',
        },
        'matrices': {
            'identity': '[[1, 0], [0, 1]]',
            'rotation_90': '[[0, -1], [1, 0]]',
            'rotation_45': '[[0.707, -0.707], [0.707, 0.707]]',
            'scaling': '[[2, 0], [0, 2]]',
            'shear': '[[1, 1], [0, 1]]',
            'reflection': '[[-1, 0], [0, 1]]',
            'singular': '[[2, 1], [4, 2]]',
        }
    }
    return jsonify(presets)


if __name__ == '__main__':
    print("""
    ╔═══════════════════════════════════════════════════════════════╗
    ║                                                               ║
    ║          Linear Algebra Visualization Tool - Web              ║
    ║                                                               ║
    ║           Inspired by 3Blue1Brown's Essence of LA             ║
    ║                                                               ║
    ╚═══════════════════════════════════════════════════════════════╝

    Starting web server...
    Open http://localhost:5000 in your browser
    """)
    app.run(debug=True, host='0.0.0.0', port=5000)
