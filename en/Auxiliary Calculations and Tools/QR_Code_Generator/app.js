// =============================================================================
// Copyright (c) 2026 Raúl Salas Sahuquillo. All Rights Reserved.
// Distributed under the terms of the Raúl Private License v1.2 (RPL-v1.2).
//
// This software and associated files are part of an external research project.
// Use, study, and adaptation are permitted provided that credit is given to
// the author (Raúl Salas Sahuquillo). External contributions and Pull Requests
// are strictly not accepted.
// For full terms and conditions, see the LICENSE file in the project root.
// =============================================================================

/* ============================================
   QR Studio — Application Logic
   ============================================ */

(function () {
    'use strict';

    // ── State ────────────────────────────────────────
    const state = {
        url: '',
        dotType: 'square',
        cornerSquareType: 'square',
        cornerDotType: 'square',
        size: 300,
        margin: 10,
        errorCorrection: 'M',
        colorMode: 'single',
        dotColor: '#1a1a2e',
        gradientType: 'linear',
        gradientColor1: '#818cf8',
        gradientColor2: '#c084fc',
        gradientRotation: 0,
        bgColor: '#ffffff',
        cornerColor: '#1a1a2e',
        logoImage: null,
        logoSize: 0.4,
        logoMargin: 5,
        logoHideDots: true,
    };

    let qrCode = null;
    let debounceTimer = null;

    // ── DOM Elements ─────────────────────────────────
    const $ = (sel) => document.querySelector(sel);
    const $$ = (sel) => document.querySelectorAll(sel);

    const urlInput = $('#url-input');
    const pasteBtn = $('#paste-btn');
    const generateBtn = $('#generate-btn');
    const qrCanvas = $('#qr-canvas');
    const previewPlaceholder = $('#preview-placeholder');
    const downloadActions = $('#download-actions');
    const downloadPng = $('#download-png');
    const downloadSvg = $('#download-svg');
    const downloadJpeg = $('#download-jpeg');

    const sizeSlider = $('#size-slider');
    const sizeValue = $('#size-value');
    const marginSlider = $('#margin-slider');
    const marginValue = $('#margin-value');
    const errorCorrectionSelect = $('#error-correction');

    const dotColor = $('#dot-color');
    const dotColorHex = $('#dot-color-hex');
    const bgColor = $('#bg-color');
    const bgColorHex = $('#bg-color-hex');
    const cornerColor = $('#corner-color');
    const cornerColorHex = $('#corner-color-hex');

    const gradientColor1 = $('#gradient-color-1');
    const gradientColor1Hex = $('#gradient-color-1-hex');
    const gradientColor2 = $('#gradient-color-2');
    const gradientColor2Hex = $('#gradient-color-2-hex');
    const gradientRotation = $('#gradient-rotation');
    const gradientRotationValue = $('#gradient-rotation-value');

    const singleColorGroup = $('#single-color-group');
    const gradientColorGroup = $('#gradient-color-group');

    const logoInput = $('#logo-input');
    const logoUploadArea = $('#logo-upload-area');
    const logoPlaceholder = $('#logo-placeholder');
    const logoPreview = $('#logo-preview');
    const logoPreviewImg = $('#logo-preview-img');
    const logoRemove = $('#logo-remove');
    const logoSizeSlider = $('#logo-size-slider');
    const logoSizeValue = $('#logo-size-value');
    const logoMarginSlider = $('#logo-margin-slider');
    const logoMarginValue = $('#logo-margin-value');
    const logoDotsHide = $('#logo-dots-hide');

    // ── Color Presets ────────────────────────────────
    const COLOR_PRESETS = {
        midnight: { gradient1: '#667eea', gradient2: '#764ba2', bg: '#ffffff', corner: '#3d3d80' },
        sunset: { gradient1: '#f093fb', gradient2: '#f5576c', bg: '#ffffff', corner: '#c94080' },
        ocean: { gradient1: '#4facfe', gradient2: '#00f2fe', bg: '#ffffff', corner: '#0066aa' },
        forest: { gradient1: '#43e97b', gradient2: '#38f9d7', bg: '#ffffff', corner: '#1a8050' },
        fire: { gradient1: '#fa709a', gradient2: '#fee140', bg: '#ffffff', corner: '#d04050' },
        monochrome: { gradient1: '#2d2d2d', gradient2: '#0a0a0a', bg: '#ffffff', corner: '#000000' },
        neon: { gradient1: '#00ff87', gradient2: '#60efff', bg: '#0a0a1a', corner: '#00cc6a' },
        royal: { gradient1: '#a855f7', gradient2: '#3b82f6', bg: '#ffffff', corner: '#6d28d9' },
    };

    // ── Initialization ───────────────────────────────
    function init() {
        setupTabs();
        setupStyleOptions();
        setupColorControls();
        setupSliders();
        setupLogo();
        setupUrlInput();
        setupDownloads();
        setupColorPresets();
    }

    // ── Tabs ─────────────────────────────────────────
    function setupTabs() {
        $$('.tab').forEach((tab) => {
            tab.addEventListener('click', () => {
                $$('.tab').forEach((t) => t.classList.remove('tab--active'));
                tab.classList.add('tab--active');

                const target = tab.dataset.tab;
                $$('.tab-content').forEach((c) => c.classList.remove('tab-content--active'));
                $(`[data-content="${target}"]`).classList.add('tab-content--active');
            });
        });
    }

    // ── Style Options ────────────────────────────────
    function setupStyleOptions() {
        // Dot styles
        $$('[data-dot]').forEach((btn) => {
            btn.addEventListener('click', () => {
                $$('[data-dot]').forEach((b) => b.classList.remove('style-option--active'));
                btn.classList.add('style-option--active');
                state.dotType = btn.dataset.dot;
                debouncedGenerate();
            });
        });

        // Corner square styles
        $$('[data-corner-square]').forEach((btn) => {
            btn.addEventListener('click', () => {
                $$('[data-corner-square]').forEach((b) => b.classList.remove('style-option--active'));
                btn.classList.add('style-option--active');
                state.cornerSquareType = btn.dataset.cornerSquare;
                debouncedGenerate();
            });
        });

        // Corner dot styles
        $$('[data-corner-dot]').forEach((btn) => {
            btn.addEventListener('click', () => {
                $$('[data-corner-dot]').forEach((b) => b.classList.remove('style-option--active'));
                btn.classList.add('style-option--active');
                state.cornerDotType = btn.dataset.cornerDot;
                debouncedGenerate();
            });
        });
    }

    // ── Color Controls ───────────────────────────────
    function setupColorControls() {
        // Color mode toggle (single/gradient)
        $$('#color-mode-toggle .toggle').forEach((btn) => {
            btn.addEventListener('click', () => {
                $$('#color-mode-toggle .toggle').forEach((b) => b.classList.remove('toggle--active'));
                btn.classList.add('toggle--active');
                state.colorMode = btn.dataset.mode;

                if (state.colorMode === 'single') {
                    singleColorGroup.classList.remove('hidden');
                    gradientColorGroup.classList.add('hidden');
                } else {
                    singleColorGroup.classList.add('hidden');
                    gradientColorGroup.classList.remove('hidden');
                }
                debouncedGenerate();
            });
        });

        // Gradient type toggle
        $$('[data-gradient-type]').forEach((btn) => {
            btn.addEventListener('click', () => {
                $$('[data-gradient-type]').forEach((b) => b.classList.remove('toggle--active'));
                btn.classList.add('toggle--active');
                state.gradientType = btn.dataset.gradientType;
                debouncedGenerate();
            });
        });

        // Sync color pickers with hex inputs
        syncColorPair(dotColor, dotColorHex, (v) => { state.dotColor = v; });
        syncColorPair(bgColor, bgColorHex, (v) => { state.bgColor = v; });
        syncColorPair(cornerColor, cornerColorHex, (v) => { state.cornerColor = v; });
        syncColorPair(gradientColor1, gradientColor1Hex, (v) => { state.gradientColor1 = v; });
        syncColorPair(gradientColor2, gradientColor2Hex, (v) => { state.gradientColor2 = v; });
    }

    function syncColorPair(colorInput, hexInput, onUpdate) {
        colorInput.addEventListener('input', () => {
            hexInput.value = colorInput.value;
            onUpdate(colorInput.value);
            debouncedGenerate();
        });

        hexInput.addEventListener('input', () => {
            const val = hexInput.value;
            if (/^#[0-9A-Fa-f]{6}$/.test(val)) {
                colorInput.value = val;
                onUpdate(val);
                debouncedGenerate();
            }
        });

        hexInput.addEventListener('blur', () => {
            let val = hexInput.value.trim();
            if (!val.startsWith('#')) val = '#' + val;
            if (/^#[0-9A-Fa-f]{6}$/.test(val)) {
                hexInput.value = val;
                colorInput.value = val;
                onUpdate(val);
                debouncedGenerate();
            } else {
                hexInput.value = colorInput.value;
            }
        });
    }

    // ── Sliders ──────────────────────────────────────
    function setupSliders() {
        sizeSlider.addEventListener('input', () => {
            state.size = parseInt(sizeSlider.value);
            sizeValue.textContent = sizeSlider.value;
            debouncedGenerate();
        });

        marginSlider.addEventListener('input', () => {
            state.margin = parseInt(marginSlider.value);
            marginValue.textContent = marginSlider.value;
            debouncedGenerate();
        });

        errorCorrectionSelect.addEventListener('change', () => {
            state.errorCorrection = errorCorrectionSelect.value;
            debouncedGenerate();
        });

        gradientRotation.addEventListener('input', () => {
            state.gradientRotation = parseInt(gradientRotation.value);
            gradientRotationValue.textContent = gradientRotation.value;
            debouncedGenerate();
        });

        logoSizeSlider.addEventListener('input', () => {
            state.logoSize = parseFloat(logoSizeSlider.value);
            logoSizeValue.textContent = logoSizeSlider.value;
            debouncedGenerate();
        });

        logoMarginSlider.addEventListener('input', () => {
            state.logoMargin = parseInt(logoMarginSlider.value);
            logoMarginValue.textContent = logoMarginSlider.value;
            debouncedGenerate();
        });

        logoDotsHide.addEventListener('change', () => {
            state.logoHideDots = logoDotsHide.checked;
            debouncedGenerate();
        });
    }

    // ── Logo Upload ──────────────────────────────────
    function setupLogo() {
        logoUploadArea.addEventListener('click', (e) => {
            if (e.target === logoRemove || logoRemove.contains(e.target)) return;
            logoInput.click();
        });

        logoInput.addEventListener('change', (e) => {
            if (e.target.files && e.target.files[0]) {
                handleLogoFile(e.target.files[0]);
            }
        });

        // Drag & drop
        logoUploadArea.addEventListener('dragover', (e) => {
            e.preventDefault();
            logoUploadArea.classList.add('drag-over');
        });

        logoUploadArea.addEventListener('dragleave', () => {
            logoUploadArea.classList.remove('drag-over');
        });

        logoUploadArea.addEventListener('drop', (e) => {
            e.preventDefault();
            logoUploadArea.classList.remove('drag-over');
            if (e.dataTransfer.files && e.dataTransfer.files[0]) {
                handleLogoFile(e.dataTransfer.files[0]);
            }
        });

        logoRemove.addEventListener('click', (e) => {
            e.stopPropagation();
            state.logoImage = null;
            logoInput.value = '';
            logoPlaceholder.classList.remove('hidden');
            logoPreview.classList.add('hidden');
            debouncedGenerate();
        });
    }

    function handleLogoFile(file) {
        if (file.size > 2 * 1024 * 1024) {
            alert('The image is too large. Maximum size is 2MB.');
            return;
        }

        const reader = new FileReader();
        reader.onload = (e) => {
            state.logoImage = e.target.result;
            logoPreviewImg.src = e.target.result;
            logoPlaceholder.classList.add('hidden');
            logoPreview.classList.remove('hidden');
            debouncedGenerate();
        };
        reader.readAsDataURL(file);
    }

    // ── Color Presets ────────────────────────────────
    function setupColorPresets() {
        $$('.preset-swatch').forEach((btn) => {
            btn.addEventListener('click', () => {
                const preset = COLOR_PRESETS[btn.dataset.preset];
                if (!preset) return;

                // Switch to gradient mode
                state.colorMode = 'gradient';
                $$('#color-mode-toggle .toggle').forEach((b) => b.classList.remove('toggle--active'));
                $('#toggle-gradient').classList.add('toggle--active');
                singleColorGroup.classList.add('hidden');
                gradientColorGroup.classList.remove('hidden');

                // Apply colors
                state.gradientColor1 = preset.gradient1;
                state.gradientColor2 = preset.gradient2;
                state.bgColor = preset.bg;
                state.cornerColor = preset.corner;

                // Update inputs
                gradientColor1.value = preset.gradient1;
                gradientColor1Hex.value = preset.gradient1;
                gradientColor2.value = preset.gradient2;
                gradientColor2Hex.value = preset.gradient2;
                bgColor.value = preset.bg;
                bgColorHex.value = preset.bg;
                cornerColor.value = preset.corner;
                cornerColorHex.value = preset.corner;

                // Micro-animation feedback
                btn.style.transform = 'scale(0.9)';
                setTimeout(() => { btn.style.transform = ''; }, 150);

                debouncedGenerate();
            });
        });
    }

    // ── URL Input ────────────────────────────────────
    function setupUrlInput() {
        urlInput.addEventListener('input', () => {
            state.url = urlInput.value.trim();
            debouncedGenerate();
        });

        urlInput.addEventListener('keydown', (e) => {
            if (e.key === 'Enter') {
                e.preventDefault();
                generateQR();
            }
        });

        pasteBtn.addEventListener('click', async () => {
            try {
                const text = await navigator.clipboard.readText();
                urlInput.value = text;
                state.url = text.trim();
                urlInput.focus();
                generateQR();
            } catch {
                // Fallback — focus the input for manual paste
                urlInput.focus();
            }
        });

        generateBtn.addEventListener('click', () => {
            if (!state.url) {
                urlInput.classList.add('shake');
                urlInput.focus();
                setTimeout(() => urlInput.classList.remove('shake'), 500);
                return;
            }
            generateQR();
        });
    }

    // ── Downloads ────────────────────────────────────
    function setupDownloads() {
        downloadPng.addEventListener('click', () => downloadQR('png'));
        downloadSvg.addEventListener('click', () => downloadQR('svg'));
        downloadJpeg.addEventListener('click', () => downloadQR('jpeg'));
    }

    function downloadQR(format) {
        if (!qrCode) return;

        const extension = format === 'jpeg' ? 'jpg' : format;
        qrCode.download({
            name: `qr-studio-${Date.now()}`,
            extension: extension,
        });
    }

    // ── QR Generation ────────────────────────────────
    function debouncedGenerate() {
        clearTimeout(debounceTimer);
        debounceTimer = setTimeout(() => {
            if (state.url) generateQR();
        }, 300);
    }

    function buildOptions() {
        const options = {
            width: state.size,
            height: state.size,
            data: state.url,
            margin: state.margin,
            type: 'canvas',
            qrOptions: {
                errorCorrectionLevel: state.errorCorrection,
            },
            dotsOptions: {
                type: state.dotType,
            },
            cornersSquareOptions: {
                type: state.cornerSquareType,
                color: state.cornerColor,
            },
            cornersDotOptions: {
                type: state.cornerDotType,
                color: state.cornerColor,
            },
            backgroundOptions: {
                color: state.bgColor,
            },
        };

        // Dot color (single or gradient)
        if (state.colorMode === 'single') {
            options.dotsOptions.color = state.dotColor;
        } else {
            options.dotsOptions.gradient = {
                type: state.gradientType,
                rotation: (state.gradientRotation * Math.PI) / 180,
                colorStops: [
                    { offset: 0, color: state.gradientColor1 },
                    { offset: 1, color: state.gradientColor2 },
                ],
            };
        }

        // Logo
        if (state.logoImage) {
            options.image = state.logoImage;
            options.imageOptions = {
                crossOrigin: 'anonymous',
                margin: state.logoMargin,
                imageSize: state.logoSize,
                hideBackgroundDots: state.logoHideDots,
            };
            // Use higher error correction when a logo is present
            if (['L', 'M'].includes(state.errorCorrection)) {
                options.qrOptions.errorCorrectionLevel = 'Q';
            }
        }

        return options;
    }

    function generateQR() {
        if (!state.url) return;

        const options = buildOptions();

        // Clear previous QR
        qrCanvas.innerHTML = '';

        if (qrCode) {
            qrCode.update(options);
        } else {
            qrCode = new QRCodeStyling(options);
        }

        qrCode.append(qrCanvas);

        // Show QR, hide placeholder
        previewPlaceholder.classList.add('hidden');
        qrCanvas.classList.remove('hidden');
        downloadActions.classList.remove('hidden');
    }

    // ── Boot ─────────────────────────────────────────
    init();
})();
