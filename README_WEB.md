# Linear Algebra Visualization - Web Version

一个交互式的Web线性代数可视化工具，类似3Blue1Brown风格。

## 功能特性

### 核心可视化操作
- **向量操作**：单个向量、向量加减法、数乘
- **向量积**：点积、叉积、标量三重积
- **线性变换**：基向量变换、网格变换、行列式可视化
- **常用变换**：旋转、剪切、缩放、反射

### Web交互功能
- 实时修改向量和矩阵值
- 动画播放控制：播放、暂停、重播、步进
- 可调节动画速度
- 进度滑块手动控制动画帧
- 预设值快速填充
- 自动验证输入格式

## 安装依赖

```bash
pip install flask matplotlib numpy
```

## 运行Web应用

```bash
python web_app.py
```

然后在浏览器中打开：`http://localhost:5000`

## 使用说明

### 1. 选择操作
从左侧面板选择要可视化的操作类型。

### 2. 设置参数
- 在输入区域输入向量或矩阵值
- 支持多种格式：
  - 向量：`[2, 1]`、`2 1`、`(2, 1)`
  - 矩阵：`[[2, 1], [0, 2]]`、`2 1; 0 2`

### 3. 使用预设值
点击预设按钮快速填入常用的向量和矩阵值。

### 4. 动画控制
对于支持动画的操作（如网格变换、数乘）：
- 点击 **Play** 开始播放动画
- 点击 **Pause** 暂停动画
- 点击 **Replay** 重新播放
- 点击 **Step** 单步前进
- 使用进度滑块手动控制动画进度
- 调整速度滑块改变播放速度

### 5. 查看结果
- 可视化图表显示在右侧主区域
- 计算结果显示在结果面板
- 公式说明显示在公式面板

## 文件结构

```
linear_algebra_visualization/
├── web_app.py              # Flask Web应用
├── templates/
│   └── index.html          # 主页面模板
├── static/
│   ├── css/
│   │   └── style.css       # 样式文件
│   ├── js/
│   │   └── app.js          # 前端JavaScript
│   └── img/
│       └── placeholder.svg # 占位图片
└── src/                    # 可视化模块（复用现有代码）
    ├── vector_viz.py
    ├── transform_viz.py
    ├── product_viz.py
    └── config.py
```

## API端点

### POST /api/plot
生成可视化图表
- 参数：operation, vector/matrix 等
- 返回：base64编码的PNG图片

### POST /api/animation
生成动画帧
- 参数：operation, frame, total_frames
- 返回：指定帧的base64编码图片

### POST /api/validate
验证用户输入
- 参数：type (vector/matrix/scalar), value
- 返回：验证结果和解析后的值

### GET /api/presets
获取预设值
- 返回：向量和矩阵的预设选项

## 技术栈

- **后端**：Flask + Matplotlib
- **前端**：原生 HTML/CSS/JavaScript
- **数学计算**：NumPy

## 配色方案

使用3Blue1Brown风格的配色：
- 向量1：蓝色 `#1f77b4`
- 向量2：橙色 `#ff7f0e`
- 结果向量：红色 `#d62728`
- 网格：浅灰色 `#e0e0e0`

## 扩展开发

### 添加新的可视化操作

1. 在对应可视化模块（vector_viz.py、transform_viz.py等）添加新的可视化方法
2. 在 web_app.py 的 `/api/plot` 端点添加对应的 case
3. 在 app.js 的 `getInputHTML` 方法添加输入控件
4. 更新操作按钮和公式

### 添加新的动画效果

1. 创建新的动画逻辑
2. 在 web_app.py 的 `/api/animation` 端点添加处理
3. 在前端添加动画控制支持

## 常见问题

**Q: 动画播放不流畅？**
A: 调整速度滑块到较低值，或者减少总帧数。

**Q: 输入格式错误怎么办？**
A: 使用预设按钮填入正确格式，或参考输入提示中的示例格式。

**Q: 如何导出图片？**
A: 右键点击可视化图表选择"图片另存为"。

## 许可证

本项目仅供学习使用。
