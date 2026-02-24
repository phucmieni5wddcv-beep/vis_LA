# Linear Algebra Visualization Tool

An interactive web-based linear algebra visualization tool inspired by 3Blue1Brown's Essence of Linear Algebra.

## Features

- **Vector Operations**: Single vector, addition, subtraction, scalar multiplication
- **Vector Products**: Dot product, cross product (3D)
- **Linear Transformations**: Basis vectors, grid transformations, determinant
- **Common Transforms**: Explore rotation, scaling, shear, reflection
- **Real-time Animation**: Watch transformations animate smoothly
- **Adaptive Visualization**: Automatically scales to fit your vectors

## Getting Started

### Prerequisites

```bash
pip3 install -r requirements_web.txt
```

### Running the Web App

```bash
# Option 1: Using the launcher script
bash run_web.sh

# Option 2: Direct execution
python3 web_app.py
```

Then open http://localhost:5000 in your browser.

## Project Structure

```
linear_algebra_visualization/
├── web_app.py              # Flask web application
├── requirements_web.txt       # Python dependencies
├── run_web.sh              # Quick start script
├── src/                     # Backend visualization modules
│   ├── config.py          # Configuration and utilities
│   ├── vector_viz.py      # Vector visualization
│   ├── transform_viz.py    # Linear transformations
│   ├── product_viz.py     # Dot/cross products
│   └── utils.py           # Input parsing
├── templates/                # HTML templates
│   └── index.html
└── static/                   # Frontend assets
    ├── css/
    │   └── style.css
    ├── js/
    │   └── app.js
    └── img/
        └── placeholder.svg
```

## Tech Stack

- **Backend**: Python 3.9+ with Flask
- **Visualization**: Matplotlib with non-interactive backend
- **Frontend**: Vanilla JavaScript (no frameworks required)
- **Styling**: Custom CSS with 3Blue1Brown-inspired colors

## License

MIT License - Feel free to use and modify!
