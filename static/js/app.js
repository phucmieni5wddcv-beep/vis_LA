// Linear Algebra Visualization - Frontend JavaScript

class LinearAlgebraApp {
    constructor() {
        this.currentOperation = 'single_vector';
        this.animationState = {
            isPlaying: false,
            currentFrame: 0,
            totalFrames: 60,
            speed: 5,
            intervalId: null
        };

        this.init();
    }

    init() {
        this.bindEvents();
        this.setupOperation('single_vector');
        this.loadPresets();
    }

    bindEvents() {
        // Operation buttons
        document.querySelectorAll('.op-btn').forEach(btn => {
            btn.addEventListener('click', () => {
                document.querySelectorAll('.op-btn').forEach(b => b.classList.remove('active'));
                btn.classList.add('active');
                this.setupOperation(btn.dataset.op);
            });
        });

        // Visualize button
        document.getElementById('visualize-btn').addEventListener('click', () => {
            this.visualize();
        });

        // Reset button
        document.getElementById('reset-btn').addEventListener('click', () => {
            this.reset();
        });

        // Animation controls
        document.getElementById('play-btn').addEventListener('click', () => this.playAnimation());
        document.getElementById('pause-btn').addEventListener('click', () => this.pauseAnimation());
        document.getElementById('replay-btn').addEventListener('click', () => this.replayAnimation());
        document.getElementById('step-btn').addEventListener('click', () => this.stepAnimation());

        // Slider controls
        document.getElementById('progress-slider').addEventListener('input', (e) => {
            this.animationState.currentFrame = Math.floor(
                (e.target.value / 100) * (this.animationState.totalFrames - 1)
            );
            this.updateAnimationFrame();
        });

        document.getElementById('speed-slider').addEventListener('input', (e) => {
            this.animationState.speed = parseInt(e.target.value);
            document.getElementById('speed-value').textContent = `${this.animationState.speed}x`;
            if (this.animationState.isPlaying) {
                this.pauseAnimation();
                this.playAnimation();
            }
        });

        // Live update on input change
        this.setupLiveUpdate();
    }

    setupLiveUpdate() {
        // Debounce function for live updates
        let debounceTimer;
        const debouncedUpdate = () => {
            clearTimeout(debounceTimer);
            debounceTimer = setTimeout(() => this.visualize(), 500);
        };

        // Add listeners to all input fields (will be added dynamically)
        document.getElementById('input-controls').addEventListener('input', (e) => {
            if (e.target.matches('input[type="text"], input[type="number"]')) {
                debouncedUpdate();
            }
        });
    }

    async setupOperation(operation) {
        this.currentOperation = operation;
        const inputControls = document.getElementById('input-controls');
        const animationSection = document.getElementById('animation-section');

        // Update input controls based on operation
        inputControls.innerHTML = this.getInputHTML(operation);

        // Show/hide animation controls
        const hasAnimation = ['grid_transformation', 'scalar_multiplication'].includes(operation);
        animationSection.style.display = hasAnimation ? 'block' : 'none';

        // Update formula
        this.updateFormula(operation);

        // Load presets for this operation
        this.loadOperationPresets(operation);

        // Initial visualization
        await this.visualize();
    }

    getInputHTML(operation) {
        switch (operation) {
            case 'single_vector':
                return `
                    <div class="input-group">
                        <label>Vector v</label>
                        <input type="text" id="vector" value="[2, 1]" placeholder="e.g., [2, 1]">
                        <div class="hint">Enter coordinates, e.g., [2, 1]</div>
                    </div>
                `;

            case 'vector_addition':
            case 'vector_subtraction':
                const opSymbol = operation === 'vector_addition' ? '+' : '-';
                return `
                    <div class="input-group">
                        <label>Vector v₁</label>
                        <input type="text" id="v1" value="[2, 1]" placeholder="e.g., [2, 1]">
                        <div class="preset-buttons" id="v1-presets"></div>
                    </div>
                    <div class="input-group">
                        <label>Vector v₂</label>
                        <input type="text" id="v2" value="[1, 3]" placeholder="e.g., [1, 3]">
                        <div class="preset-buttons" id="v2-presets"></div>
                    </div>
                    <p class="hint">Formula: v₁ ${opSymbol} v₂</p>
                `;

            case 'scalar_multiplication':
                return `
                    <div class="input-group">
                        <label>Vector v</label>
                        <input type="text" id="vector" value="[2, 1]" placeholder="e.g., [2, 1]">
                    </div>
                    <div class="input-group">
                        <label>Scalar k</label>
                        <input type="number" id="scalar" value="2" step="0.5" min="-5" max="5">
                        <input type="range" id="scalar-slider" value="2" step="0.5" min="-5" max="5" style="margin-top: 8px;">
                    </div>
                    <div class="input-group">
                        <label>Max Scalar (for animation)</label>
                        <input type="number" id="max_scalar" value="3" step="0.5" min="0.5" max="10">
                    </div>
                    <p class="hint">Formula: k × v</p>
                `;

            case 'dot_product':
                return `
                    <div class="input-group">
                        <label>Vector v₁</label>
                        <input type="text" id="v1" value="[3, 1]" placeholder="e.g., [3, 1]">
                        <div class="preset-buttons" id="v1-presets"></div>
                    </div>
                    <div class="input-group">
                        <label>Vector v₂</label>
                        <input type="text" id="v2" value="[2, 2]" placeholder="e.g., [2, 2]">
                        <div class="preset-buttons" id="v2-presets"></div>
                    </div>
                    <p class="hint">Formula: v₁ · v₂ = |v₁||v₂|cos(θ)</p>
                `;

            case 'cross_product':
                return `
                    <div class="input-group">
                        <label>Vector v₁ (3D)</label>
                        <input type="text" id="v1" value="[1, 0, 0]" placeholder="e.g., [1, 0, 0]">
                    </div>
                    <div class="input-group">
                        <label>Vector v₂ (3D)</label>
                        <input type="text" id="v2" value="[0, 1, 0]" placeholder="e.g., [0, 1, 0]">
                    </div>
                    <p class="hint">Formula: v₁ × v₂ (3D only)</p>
                `;

            case 'basis_vectors':
            case 'grid_transformation':
            case 'determinant':
                return `
                    <div class="input-group">
                        <label>Transformation Matrix A</label>
                        <input type="text" id="matrix" value="[[2, 1], [0, 2]]" placeholder="e.g., [[2, 1], [0, 2]]">
                        <div class="preset-buttons" id="matrix-presets"></div>
                    </div>
                    <p class="hint">Enter 2x2 matrix as [[a, b], [c, d]]</p>
                `;

            case 'common_transforms':
                return `
                    <p class="hint">Displays common transformations: Rotation, Shear, Scaling, Reflection</p>
                `;

            default:
                return `<p class="hint">Select an operation</p>`;
        }
    }

    updateFormula(operation) {
        const formulaContent = document.getElementById('formula-content');
        const formulas = {
            'single_vector': 'v = (x, y) - Represent vector as arrow from origin',
            'vector_addition': 'v₁ + v₂ - Use parallelogram rule or tip-to-tail method',
            'vector_subtraction': 'v₁ - v₂ = v₁ + (-v₂)',
            'scalar_multiplication': 'k × v - Scale vector by scalar factor k',
            'dot_product': 'v₁ · v₂ = |v₁||v₂|cos(θ) - Projection magnitude',
            'cross_product': 'v₁ × v₂ - Perpendicular vector (magnitude = area of parallelogram)',
            'basis_vectors': 'A × î = î′, A × ĵ = ĵ′',
            'grid_transformation': 'Transform all points using matrix A',
            'determinant': 'det(A) = ad - bc (area scaling factor)',
            'common_transforms': 'Explore various linear transformations'
        };
        formulaContent.textContent = formulas[operation] || '';
    }

    async loadPresets() {
        try {
            const response = await fetch('/api/presets');
            const data = await response.json();
            this.presets = data;
        } catch (error) {
            console.error('Failed to load presets:', error);
        }
    }

    loadOperationPresets(operation) {
        const v1Presets = document.getElementById('v1-presets');
        const v2Presets = document.getElementById('v2-presets');
        const matrixPresets = document.getElementById('matrix-presets');

        if (v1Presets && this.presets?.vectors) {
            v1Presets.innerHTML = Object.entries(this.presets.vectors)
                .map(([key, value]) => `<button class="preset-btn" data-target="v1" data-value="${value}">${key}</button>`)
                .join('');
        }

        if (v2Presets && this.presets?.vectors) {
            v2Presets.innerHTML = Object.entries(this.presets.vectors)
                .map(([key, value]) => `<button class="preset-btn" data-target="v2" data-value="${value}">${key}</button>`)
                .join('');
        }

        if (matrixPresets && this.presets?.matrices) {
            matrixPresets.innerHTML = Object.entries(this.presets.matrices)
                .map(([key, value]) => `<button class="preset-btn" data-target="matrix" data-value="${value}">${key}</button>`)
                .join('');
        }

        // Add click handlers for preset buttons
        document.querySelectorAll('.preset-btn').forEach(btn => {
            btn.addEventListener('click', () => {
                const target = btn.dataset.target;
                const value = btn.dataset.value;
                const input = document.getElementById(target);
                if (input) {
                    input.value = value;
                    this.visualize();
                }
            });
        });

        // Add scalar slider sync
        const scalarInput = document.getElementById('scalar');
        const scalarSlider = document.getElementById('scalar-slider');
        if (scalarInput && scalarSlider) {
            scalarInput.addEventListener('input', () => {
                scalarSlider.value = scalarInput.value;
            });
            scalarSlider.addEventListener('input', () => {
                scalarInput.value = scalarSlider.value;
            });
        }
    }

    async visualize() {
        this.showLoading(true);
        const data = this.getVisualizationData();

        try {
            const response = await fetch('/api/plot', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(data)
            });

            const result = await response.json();

            if (result.success) {
                document.getElementById('plot-image').src = result.image;

                // Update result panel
                const resultPanel = document.getElementById('result-panel');
                const resultContent = document.getElementById('result-content');

                if (result.result && Object.keys(result.result).length > 0) {
                    resultPanel.style.display = 'block';
                    let resultHTML = '';
                    for (const [key, value] of Object.entries(result.result)) {
                        if (Array.isArray(value)) {
                            resultHTML += `<p><strong>${key}:</strong> [${value.join(', ')}]</p>`;
                        } else {
                            resultHTML += `<p><strong>${key}:</strong> ${value.toFixed(4)}</p>`;
                        }
                    }
                    resultContent.innerHTML = resultHTML;
                } else {
                    resultPanel.style.display = 'none';
                }
            } else {
                this.showToast(result.error || 'Failed to generate visualization', 'error');
            }
        } catch (error) {
            console.error('Visualization error:', error);
            this.showToast('An error occurred while generating the visualization', 'error');
        } finally {
            this.showLoading(false);
        }
    }

    getVisualizationData() {
        const data = {
            operation: this.currentOperation
        };

        switch (this.currentOperation) {
            case 'single_vector':
            case 'scalar_multiplication':
                data.vector = document.getElementById('vector')?.value || '[2, 1]';
                if (this.currentOperation === 'scalar_multiplication') {
                    data.scalar = parseFloat(document.getElementById('scalar')?.value || 2);
                }
                break;

            case 'vector_addition':
            case 'vector_subtraction':
            case 'dot_product':
                data.v1 = document.getElementById('v1')?.value || '[2, 1]';
                data.v2 = document.getElementById('v2')?.value || '[1, 3]';
                break;

            case 'cross_product':
                data.v1 = document.getElementById('v1')?.value || '[1, 0, 0]';
                data.v2 = document.getElementById('v2')?.value || '[0, 1, 0]';
                break;

            case 'basis_vectors':
            case 'grid_transformation':
            case 'determinant':
                data.matrix = document.getElementById('matrix')?.value || '[[2, 1], [0, 2]]';
                break;

            case 'scalar_multiplication':
                data.max_scalar = parseFloat(document.getElementById('max_scalar')?.value || 3);
                break;
        }

        return data;
    }

    async updateAnimationFrame() {
        const data = {
            operation: this.currentOperation === 'grid_transformation' ? 'transformation' : 'scalar_mult',
            frame: this.animationState.currentFrame,
            total_frames: this.animationState.totalFrames
        };

        if (data.operation === 'transformation') {
            data.matrix = document.getElementById('matrix')?.value || '[[2, 1], [0, 2]]';
        } else {
            data.vector = document.getElementById('vector')?.value || '[2, 1]';
            data.max_scalar = parseFloat(document.getElementById('max_scalar')?.value || 3);
        }

        try {
            const response = await fetch('/api/animation', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(data)
            });

            const result = await response.json();

            if (result.success) {
                document.getElementById('plot-image').src = result.image;
                this.updateProgressSlider();
            }
        } catch (error) {
            console.error('Animation frame error:', error);
        }
    }

    playAnimation() {
        if (this.animationState.isPlaying) return;

        this.animationState.isPlaying = true;
        this.updateAnimationButtons();

        const interval = 100 / this.animationState.speed; // Base interval adjusted by speed

        this.animationState.intervalId = setInterval(() => {
            if (this.animationState.currentFrame >= this.animationState.totalFrames - 1) {
                this.pauseAnimation();
                return;
            }

            this.animationState.currentFrame++;
            this.updateAnimationFrame();
        }, interval);
    }

    pauseAnimation() {
        if (!this.animationState.isPlaying) return;

        this.animationState.isPlaying = false;
        if (this.animationState.intervalId) {
            clearInterval(this.animationState.intervalId);
            this.animationState.intervalId = null;
        }
        this.updateAnimationButtons();
    }

    replayAnimation() {
        this.pauseAnimation();
        this.animationState.currentFrame = 0;
        this.updateAnimationFrame();
        this.playAnimation();
    }

    stepAnimation() {
        this.pauseAnimation();
        if (this.animationState.currentFrame < this.animationState.totalFrames - 1) {
            this.animationState.currentFrame++;
            this.updateAnimationFrame();
        }
    }

    updateAnimationButtons() {
        const playBtn = document.getElementById('play-btn');
        const pauseBtn = document.getElementById('pause-btn');

        playBtn.disabled = this.animationState.isPlaying;
        pauseBtn.disabled = !this.animationState.isPlaying;
    }

    updateProgressSlider() {
        const progress = (this.animationState.currentFrame / (this.animationState.totalFrames - 1)) * 100;
        document.getElementById('progress-slider').value = progress;
        document.getElementById('progress-value').textContent = `${Math.round(progress)}%`;
    }

    reset() {
        // Reset all inputs to default
        this.setupOperation(this.currentOperation);
        this.animationState.currentFrame = 0;
        this.pauseAnimation();
        this.updateProgressSlider();
        this.visualize();
    }

    showLoading(show) {
        document.getElementById('loading').style.display = show ? 'block' : 'none';
        document.getElementById('plot-image').style.opacity = show ? '0.3' : '1';
    }

    showToast(message, type = 'success') {
        const toast = document.createElement('div');
        toast.className = `toast ${type}`;
        toast.textContent = message;
        document.body.appendChild(toast);

        setTimeout(() => {
            toast.remove();
        }, 3000);
    }
}

// Initialize app when DOM is ready
document.addEventListener('DOMContentLoaded', () => {
    window.app = new LinearAlgebraApp();
});
