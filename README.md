<div align="center">

# ALGORITHMS AND ARCHITECTURES
### A Theoretical-Practical Perspective from ARM Architecture to Quantum Supremacy
**Treball De Recerca (TdR 1r - 2n BAT) | 2025 – 2026**

**Author:** Raúl Salas Sahuquillo  
**Advisor:** Xavier Barberà  
**Institution:** Institut Narcís Oller (Valls, Tarragona, Spain)  
**Disciplines:** Computer Engineering, Computational Physics, Quantum Information, Robotics

<p align="center">
  <img src="TdR_assets/readme_assets/hero_badges.svg" alt="Project Badges" width="100%" />
</p>

<br/>

<img src="TdR_assets/readme_assets/divider.svg" alt="Divider" width="100%" />


</div>


<br/>
<br/>


## Executive Summary

This research work investigates and compares two contrasting paradigms of computation: **classical computing**, founded on semiconductor physics, deterministic boolean logic, and modern Reduced Instruction Set Computing (RISC/ARM); and **quantum computing**, governed by linear algebraic operations in complex Hilbert spaces, superposition, quantum entanglement, and probabilistic measurement collapse.

The Treball De Recerca (TdR 1r - 2n BAT) couples deep theoretical derivations with physical experimental implementations:

<img src="TdR_assets/readme_assets/glyph_classical.svg" alt="Classical" height="18" align="absmiddle" /> **Classical Architecture & Robotics:** Deep architectural exploration of the ARM Cortex-A76 microarchitecture (Raspberry Pi 5), comparing RISC load-store execution with x86-64 CISC instruction decoding, von Neumann memory bottlenecks, and transistor physics approaching atomic scaling limits (quantum tunneling below 3 nm). A complete autonomous robotic platform was designed and fabricated to solve the Milton Bradley *Simon* game in real time, featuring overhead computer vision (HSV thresholding via OpenCV), an asynchronous multi-threaded Flask orchestration daemon, PCA9685 12-bit PWM servo actuation over I2C, and a cross-platform Flutter control dashboard.

<img src="TdR_assets/readme_assets/glyph_quantum.svg" alt="Quantum" height="18" align="absmiddle" /> **Quantum Information & Algorithmic Supremacy:** Rigorous formulation of quantum states in Dirac notation, qubit representations on the Bloch sphere, unitary transformation matrices (Hadamard, Pauli-$`X`$, CNOT), and physical hardware implementations (superconducting transmon vs. topological Majorana qubits). Maximally entangled Bell states $\vert\Phi^+\rangle$ were benchmarked across four major quantum frameworks: **IBM Qiskit**, **Google Cirq**, **OpenQASM**, and **Microsoft Q#**. Algorithmic speedup was empirically verified by comparing classical brute-force decryption in compiled C ($`\mathcal{O}(N)`$) against Grover's quantum search ($`\mathcal{O}(\sqrt{N})`$), alongside theoretical cryptanalysis of Shor's algorithm against RSA-2048.

<img src="TdR_assets/readme_assets/glyph_wavefunction.svg" alt="Tools" height="18" align="absmiddle" /> **Auxiliary Scientific Computing Tools:** Development of dedicated utility suites including a vector-based QR Code Studio supporting high error correction and logo embedding, an automated web-based APA 7th edition citation engine, and LaTeX-driven 3D electron probability density wave function visualizations for the Hydrogen atom.

<div align="center">
  <img src="TdR_assets/readme_assets/divider.svg" alt="Divider" width="100%" />
</div>

## Treball De Recerca (TdR 1r - 2n BAT) Monograph (200 Pages)

The full 200-page academic defense monograph is published in this repository in both Catalan (original defense manuscript) and English, featuring identical page counts, typography, institutional headers, schematic diagrams, and truth tables:

| Document Title | Language | Pagination | Format | Direct Repository Path |
| :--- | :--- | :--- | :--- | :--- |
| **TDR: Algorismes i arquitectures: una visió teòrico-pràctica des de l’arquitectura ARM fins a la supremacia quàntica** | Catalan (Original) | 200 pages | PDF (A4) | [`ca/TDR _ Algorismes i arquitectures...pdf`](ca/TDR%20_%20Algorismes%20i%20arquitectures_%20una%20visi%C3%B3%20te%C3%B2rico-pr%C3%A0ctica%20des%20de%20l%E2%80%99arquitectura%20ARM%20fins%20a%20la%20supremacia%20qu%C3%A0ntica%20-%20Ra%C3%BAl%20Salas%20Sahuquillo.pdf) |
| **Research Project: Algorithms and Architectures: A Theoretical-Practical Perspective from ARM Architecture to Quantum Supremacy** | English (Translated) | 200 pages | PDF (A4) | [`en/TDR _ Algorithms and Architectures...pdf`](en/TDR%20_%20Algorithms%20and%20Architectures_%20A%20Theoretical-Practical%20Perspective%20from%20ARM%20Architecture%20to%20Quantum%20Supremacy%20-%20Ra%C3%BAl%20Salas%20Sahuquillo.pdf) |

<div align="center">
  <img src="TdR_assets/readme_assets/divider.svg" alt="Divider" width="100%" />
</div>

## Autonomous Simon Robotics System

A core component of the experimental defense is an autonomous perception-action robotic machine designed to physically interact with and beat the electronic game *Simon*.

### Physical Hardware Demonstration

The system was physically demonstrated and recorded during continuous autonomous gameplay:

<div align="center">
  <a href="https://www.youtube.com/watch?v=sQjA1Y8Rbfo" target="_blank" rel="noopener noreferrer">
    <img src="TdR_assets/readme_assets/simon_video_card.png" alt="Autonomous Simon Game Machine - Hardware Demonstration Video" width="880" style="max-width: 100%; border-radius: 8px; box-shadow: 0 8px 30px rgba(0,0,0,0.5);" />
  </a>
  <p align="center">
    <sub><strong>Video Demonstration:</strong> Autonomous Simon gameplay showing real-time perception, debounced sequence capture, and inverse servo playback. <a href="https://www.youtube.com/watch?v=sQjA1Y8Rbfo" target="_blank" rel="noopener noreferrer"><strong>Watch on YouTube (0:45 HD)</strong></a></sub>
  </p>
</div>

### System Architecture Pipeline

The autonomous machine operates on a closed-loop perception, decision, and actuation pipeline:

<p align="center">
  <img src="TdR_assets/readme_assets/simon_architecture.svg" alt="Autonomous Simon System Architecture Pipeline" width="100%" />
</p>

### Technical Subsystems

<img src="TdR_assets/readme_assets/glyph_kinematic.svg" alt="Subsystem" height="18" align="absmiddle" /> **Perception Pipeline (Computer Vision):**

- An overhead camera captures frames at 30 FPS under calibrated illumination.
- OpenCV processes frames in HSV color space to eliminate specular highlights and environmental reflection artifacts.
- Region of Interest (ROI) bounding boxes isolate the four quadrants: Green (`Verd`), Red (`Vermell`), Yellow (`Groc`), and Blue (`Blau`).
- A temporal brightness hysteresis filter suppresses false triggers, debouncing game blink pulses and tracking active sequence transitions.

<img src="TdR_assets/readme_assets/glyph_kinematic.svg" alt="Subsystem" height="18" align="absmiddle" /> **Orchestration & State Machine:**

- Multi-threaded Python server (`simon.py`) maintaining game state, sequence memory buffers, and operational locks.
- Exposes RESTful JSON endpoints (`/get_estat`, `/actuar`, `/reiniciar`) and Server-Sent Events (SSE) for low-latency client telemetry.

<img src="TdR_assets/readme_assets/glyph_kinematic.svg" alt="Subsystem" height="18" align="absmiddle" /> **Physical Actuation (PWM Servo Kinematics):**

- An Adafruit PCA9685 16-channel 12-bit PWM driver communicates with the Raspberry Pi over I2C (`0x40`) at a 50 Hz refresh frequency.
- High-torque digital servos mounted on the custom vertical gantry are calibrated across precise strike angles and neutral clearance positions (0.3s strike debounce) to physically depress the rubber-dome game buttons.

<img src="TdR_assets/readme_assets/glyph_kinematic.svg" alt="Subsystem" height="18" align="absmiddle" /> **Cross-Platform Telemetry Client:**

- Flutter application (`simon_app`) providing real-time camera stream visualizers, dynamic IP network binding, sequence telemetry, and manual actuator calibration triggers.

### Physical Robotic Apparatus & Build Gallery

The physical embodiment consists of a precision-machined vertical cantilever gantry, downward-facing vision sensor, custom servo linkage assembly, and Raspberry Pi embedded controller:

| Complete Robotic Gantry Overview | Cantilever Arm & Control Unit |
| :---: | :---: |
| <img src="TdR_assets/Imatge-1.jpg" alt="Complete Autonomous Simon Robotic Gantry" width="420" /> | <img src="TdR_assets/Imatge-2.jpg" alt="Cantilever Arm and Processing Unit" width="420" /> |
| **Physical Gantry & Structure:** Vertical timber cantilever rig designed to isolate mechanical vibration from the game base while positioning the camera directly perpendicular to the Simon console. | **Host Controller & Breadboard Assembly:** Overhead view showing the Raspberry Pi 4 Model B, ribbon GPIO breakout, hardware push-button inputs, and structural cantilever arm. |

| Actuation Subsystem & Servo Linkages | Embedded Processing Core & GPIO |
| :---: | :---: |
| <img src="TdR_assets/Imatge-4.jpg" alt="Actuation Subsystem with 4x High-Torque Servos" width="420" /> | <img src="TdR_assets/Imatge-6.jpg" alt="Raspberry Pi 4 Model B Embedded Core" width="420" /> |
| **Actuator Base & PCA9685 Driver:** 4x high-torque digital servos with custom mechanical plungers positioned over the Simon Swipe quadrants, wired directly to the PCA9685 I2C 12-bit PWM driver. | **Embedded Processing Core:** Raspberry Pi 4 Model B equipped with dual-fan active cooling heatsink, logic level wiring, and diagnostic hardware switches mounted on the distribution breadboard. |

<div align="center">
  <img src="TdR_assets/Imatge-5.jpg" alt="Overhead Downward-Facing Perception Camera Sensor" width="720" style="max-width: 100%; border-radius: 8px; box-shadow: 0 4px 20px rgba(0,0,0,0.35);" />
  <p align="center">
    <sub><strong>Perception Sensor Assembly:</strong> Downward-facing camera module mounted under the rigid cantilever arm, calibrated for orthogonal perspective and minimal optical distortion across the four color pads.</sub>
  </p>
</div>

### Human-Machine Interfaces & Telemetry Systems

The autonomous machine features full remote observability and control through dual web and mobile telemetry interfaces:

<img src="TdR_assets/readme_assets/glyph_telemetry.svg" alt="Telemetry" height="18" align="absmiddle" /> **Real-Time Web Telemetry & Computer Vision Dashboard**

A responsive dashboard hosted on the embedded Flask server streams real-time OpenCV HSV threshold masks, live quadrant activation percentages, and state transitions over the local network:

<div align="center">
  <img src="TdR_assets/Imatge-9.png" alt="Real-Time OpenCV HSV Web Telemetry Dashboard" width="880" style="max-width: 100%; border-radius: 8px; box-shadow: 0 8px 30px rgba(0,0,0,0.35);" />
  <p align="center">
    <sub><strong>Web Telemetry Dashboard:</strong> Live OpenCV computer vision stream showing binary threshold masks and activation percentages for Green (97.9%), Red (98.3%), Yellow (97.6%), and Blue (97.6%), alongside current game state buffers (<code>Estat: Jugador</code>) and manual servo trigger controls.</sub>
  </p>
</div>

<img src="TdR_assets/readme_assets/glyph_telemetry.svg" alt="Telemetry" height="18" align="absmiddle" /> **Cross-Platform Mobile Telemetry (Flutter)**

A native mobile client developed with Flutter (`simon_app`) interfaces with the robot over asynchronous HTTP REST streams, providing mobile monitoring and manual override capabilities:

| Splash & Network Initialization | Real-Time Telemetry & Actuator Controller |
| :---: | :---: |
| <img src="TdR_assets/Imatge-8.png" alt="Simon App TdR Splash Screen" width="340" /> | <img src="TdR_assets/Imatge-7.png" alt="Simon App Real-Time Controller Screen" width="340" /> |
| **Splash & Configuration View:** Mobile welcome interface connecting to the embedded Raspberry Pi node (`http://172.19.217.25:5000`). | **Live Controller Interface:** Real-time game state monitoring (`Estat: Jugador`), registered sequence buffer chips, and instant manual servo actuation trigger (<code>Moure Servos</code>). |

<div align="center">
  <img src="TdR_assets/readme_assets/divider.svg" alt="Divider" width="100%" />
</div>

## Quantum vs. Classical Computational Paradigms

<p align="center">
  <img src="TdR_assets/readme_assets/quantum_pipeline.svg" alt="Quantum vs Classical Computing Architecture" width="100%" />
</p>

### Mathematical Foundations & Algorithmic Scaling

The Treball De Recerca (TdR 1r - 2n BAT) develops the algebraic and physical differences separating classical bits from quantum information:

| Metric | Classical Computing (ARM Cortex-A76) | Quantum Computing (Superconducting QPU) |
| :--- | :--- | :--- |
| **Information Unit** | Bit: $`b \in \{0, 1\}`$ | Qubit: $\vert\psi\rangle = \alpha\vert 0\rangle + \beta\vert 1\rangle \quad (\vert\alpha\vert^2 + \vert\beta\vert^2 = 1)$ |
| **Physical Substrate** | Silicon CMOS Transistor (MOSFET Gate Saturation) | Josephson Junction / Superconducting Transmon LC Circuit |
| **State Space Dimension** | $N$ bits store 1 state of $2^N$ possibilities simultaneously | $N$ qubits store superposition of all $2^N$ states simultaneously |
| **Logic Operations** | Irreversible Boolean Logic (AND, OR, NOT, NAND) | Reversible Unitary Transformations ($U^\dagger U = I$) |
| **Key Transformations** | Boolean algebraic reduction, De Morgan's laws | Hadamard ($H$), Pauli ($X, Y, Z$), Phase ($S, T$), Controlled-NOT ($CNOT$) |
| **Search Complexity** | Classical Brute Force: $\mathcal{O}(N)$ | Grover's Quantum Amplitude Amplification: $\mathcal{O}(\sqrt{N})$ |
| **Prime Factorization** | General Number Field Sieve: Sub-exponential $\mathcal{O}\left(\exp\left(c \sqrt[3]{\ln N (\ln \ln N)^2}\right)\right)$ | Shor's Algorithm: Polynomial $\mathcal{O}((\log N)^3)$ |

### Multi-Framework Quantum Verification

Maximally entangled Bell states (EPR pairs) were constructed and evaluated across four distinct frameworks:

$$\vert\Phi^+\rangle = \frac{1}{\sqrt{2}}(\vert 00\rangle + \vert 11\rangle)$$

<p align="left">
  <img src="TdR_assets/readme_assets/glyph_bell_pair.svg" alt="Bell Pair" height="20" align="absmiddle" />
  <strong>IBM Qiskit (<code>qiskit</code>):</strong> Evaluated on IBM Aer simulator using statevector and QASM backends with measurement shot distributions.
</p>

<p align="left">
  <img src="TdR_assets/readme_assets/glyph_bell_pair.svg" alt="Bell Pair" height="20" align="absmiddle" />
  <strong>Google Cirq (<code>cirq</code>):</strong> Circuit synthesis with Moment-based unitary schedules and density matrix simulation.
</p>

<p align="left">
  <img src="TdR_assets/readme_assets/glyph_bell_pair.svg" alt="Bell Pair" height="20" align="absmiddle" />
  <strong>OpenQASM 2.0 / 3.0 (<code>.qasm</code>):</strong> Hardware-agnostic intermediate representation defining qubit allocation, gate application, and classical register collapse.
</p>

<p align="left">
  <img src="TdR_assets/readme_assets/glyph_bell_pair.svg" alt="Bell Pair" height="20" align="absmiddle" />
  <strong>Microsoft Q# (<code>.qs</code>):</strong> Operation-oriented quantum programming utilizing the Microsoft Quantum Development Kit.
</p>

<div align="center">
  <img src="TdR_assets/readme_assets/divider.svg" alt="Divider" width="100%" />
</div>

## Repository Structure

The codebase is organized in mirrored bilingual directories (`ca/` for Catalan, `en/` for English) with matching code, tests, and documentation:

```
.
├── README.md                                # Central documentation and overview
├── LICENSE                                  # Raúl Private License v1.2 (RPL-v1.2)
├── requirements.txt                         # Global Python dependencies
├── run.sh                                   # Unified interactive execution manager
├── TdR_assets/                              # Research assets, photographic gallery, and diagrams
│   ├── Imatge-*.jpg/png                     # Hardware build & telemetry interface gallery
│   ├── readme_assets/                       # Bespoke animated vector plates, glyphs, and media
│   │   ├── hero_badges.svg                  # Classical-to-quantum wavepacket & specification plate
│   │   ├── divider.svg                      # Minimalist interferometric section divider
│   │   ├── simon_architecture.svg           # Closed-loop Simon perception & PWM kinematics SVG
│   │   ├── quantum_pipeline.svg             # Silicon determinism vs. Grover Hilbert amplification SVG
│   │   ├── simon_video_card.png             # YouTube demonstration preview card
│   │   └── glyph_*.svg / step_*.svg         # Animated domain micro-glyphs and step markers
│   └── scratch/                             # Design drafts and test badges
│
├── ca/                                      # Catalan Workspace (Memòria i Codi en Català)
│   ├── TDR _ Algorismes i arquitectures...pdf # Memòria acadèmica completa (200 pàgines)
│   ├── Computació Quàntica i Simulacions/
│   │   ├── Càlcul força bruta: Ordinadors clàssics vs. Ordinadors quàntics/
│   │   │   ├── força_bruta.c                # Benchmark de força bruta en C99
│   │   │   └── desencriptacio_quantica.py   # Algorisme de Grover amb Qiskit
│   │   └── Llenguatges Quàntics: Estat de Bell/
│   │       ├── estat_de_bell(cirq).py       # Estat de Bell amb Google Cirq
│   │       ├── estat_de_bell(qiskit).py     # Estat de Bell amb IBM Qiskit
│   │       ├── bell_state.qasm              # Intermediate representation OpenQASM
│   │       └── bell_state.qs                # Implementació en Microsoft Q#
│   ├── Desenvolupament Pràctic i Computació Clàssica/
│   │   ├── Els llenguatges dels ordinadors/
│   │   │   └── Hello_World.c                # Cicle d'execució i compilació C
│   │   ├── Python: Valor humà a computacional/
│   │   │   └── huma_a_maquina.py            # Conversor ASCII, binari, octal, hex
│   │   └── Simon/
│   │       ├── simon.py                     # Servidor Flask + Visió artificial OpenCV
│   │       ├── servo.py                     # Controlador de servomotors PCA9685 I2C
│   │       ├── prova-boto.py                # Diagnòstic de maquinari GPIO
│   │       ├── prova-servo.py               # Calibratge de polsos PWM dels servos
│   │       └── simon_app/                   # Client mòbil i escriptori en Flutter
│   └── Càlculs i Eines Auxiliars/
│       ├── Citador_APA/                     # Generador web de citacions APA 7
│       ├── Generador_QR/                    # QR Studio: Generador vectorial de codis QR
│       └── LaTeX per la projecció.../       # Projecció de Densitat de Probabilitat
│
└── en/                                      # English Workspace (Treball De Recerca & Code in English)
    ├── TDR _ Algorithms and Architectures...pdf # Complete academic monograph (200 pages)
    ├── Quantum Computing and Simulations/
    │   ├── Brute Force Calculation: Classical vs Quantum Computers/
    │   │   ├── brute_force.c                # Classical brute force benchmark in C99
    │   │   └── quantum_decryption.py        # Grover's search algorithm with Qiskit
    │   └── Quantum Languages: Bell State/
    │       ├── bell_state(cirq).py          # Bell state implementation in Cirq
    │       ├── bell_state(qiskit).py        # Bell state implementation in Qiskit
    │       ├── bell_state.qasm              # OpenQASM circuit representation
    │       └── bell_state.qs                # Microsoft Q# quantum operation
    ├── Practical Development and Classical Computing/
    │   ├── Computer Languages/
    │   │   └── Hello_World.c                # Low-level execution profiling in C
    │   ├── Python: Human to Computational Value/
    │   │   └── human_to_machine.py          # Value converter to ASCII, binary, hex
    │   └── Simon/
    │       ├── simon.py                     # Flask backend + OpenCV color tracking
    │       ├── servo.py                     # PCA9685 12-bit PWM servo actuator driver
    │       ├── button_test.py               # Hardware GPIO button diagnostic
    │       ├── servo_test.py                # PWM pulse calibration utility
    │       └── simon_app/                   # Cross-platform Flutter control client
    └── Auxiliary Calculations and Tools/
        ├── APA_Citation_Generator/          # Web-based APA 7 citation utility
        ├── QR_Code_Generator/               # QR Studio: Vector QR code design suite
        └── LaTeX for Probability Density PDF Projection/ # Probability density LaTeX
```

<div align="center">
  <img src="TdR_assets/readme_assets/divider.svg" alt="Divider" width="100%" />
</div>

## Auxiliary Software Engineering Tools

<img src="TdR_assets/readme_assets/glyph_wavefunction.svg" alt="Tool" height="18" align="absmiddle" /> **QR Studio (Vector QR Code Suite)**

A complete client-side application for generating high-resolution vector and canvas QR codes. Built with custom styling algorithms allowing:
- Real-time error correction level selection (L 7%, M 15%, Q 25%, H 30%).
- Variable dot geometry (standard square, rounded corners, circular dots, continuous lines).
- Linear and radial color gradients across foreground patterns and background surfaces.
- Central logo compositing with automatic error compensation.
- Direct vector export to scalable SVG and high-DPI raster PNG.
- Deployed in both Catalan (`ca/Càlculs i Eines Auxiliars/Generador_QR/`) and English (`en/Auxiliary Calculations and Tools/QR_Code_Generator/`).

<img src="TdR_assets/readme_assets/glyph_wavefunction.svg" alt="Tool" height="18" align="absmiddle" /> **APA Citation Generator**

An automated, client-side web utility conforming to the American Psychological Association (APA) 7th Edition style guide:
- Dynamic field adaptation for Books, Academic Journals, Web Articles, and Conference Proceedings.
- Live formatted preview with hanging indent formatting and instant clipboard copy.

<img src="TdR_assets/readme_assets/glyph_wavefunction.svg" alt="Tool" height="18" align="absmiddle" /> **Continuous Probability Density Wave Function Projection**

A mathematical LaTeX and TikZ projection computing and visualizing the radial probability distribution $P(r) = r^2 \vert R_{nl}(r)\vert^2$ of the Hydrogen atom ground and excited states ($1s, 2s, 2p$).

<div align="center">
  <img src="TdR_assets/readme_assets/divider.svg" alt="Divider" width="100%" />
</div>

## Hardware Requirements & Electrical Wiring

To replicate the physical robotics apparatus:

### Bill of Materials (BOM)
- **Host Controller:** Raspberry Pi 4 Model B (or Raspberry Pi 5) running Raspberry Pi OS (64-bit Bookworm).
- **Vision Sensor:** Raspberry Pi Camera Module mounted orthogonally on the overhead cantilever gantry.
- **PWM Controller:** Adafruit PCA9685 16-Channel 12-bit I2C Bus Driver (`0x40`).
- **Actuators:** 4x High-torque digital servos (metal gear, 20-25 kg-cm) with custom mechanical plunger linkages.
- **Power Supply:** External 5V 3A DC regulated power supply connected to the PCA9685 power terminal block (servos must never draw current directly from Raspberry Pi 5V header rails).
- **Target Console:** Electronic Simon game (*Simon Swipe* / Milton Bradley / Hasbro reissue).

### Electrical Interconnection Table
| PCA9685 Pin | Raspberry Pi Pin | Physical Header Pin | Signal Description |
| :--- | :--- | :--- | :--- |
| **VCC** | 3.3V Power | Pin 1 | Logic Level Voltage |
| **SDA** | GPIO 2 (SDA1) | Pin 3 | I2C Data Line |
| **SCL** | GPIO 3 (SCL1) | Pin 5 | I2C Clock Line |
| **GND** | Ground | Pin 6 | Common Logic Ground |
| **V+** | External 5V (+) | External PSU | Servo Rail Operating Power (5V 3A) |
| **GND (Power)** | External 5V (-) | External PSU | Common Power Ground (bridged to Pi GND) |

<div align="center">
  <img src="TdR_assets/readme_assets/divider.svg" alt="Divider" width="100%" />
</div>

## Quick Start & Interactive Runner

The repository provides a single interactive terminal launcher (`run.sh`) that manages environments, runs benchmarks, starts server processes, and launches web tools.

<img src="TdR_assets/readme_assets/step_01.svg" alt="Step 01" height="18" align="absmiddle" /> **Clone the Repository**

```bash
git clone https://github.com/RaulSalasSahuquillo/algorithms-and-architectures-arm-to-quantum.git
cd algorithms-and-architectures-arm-to-quantum
```

<img src="TdR_assets/readme_assets/step_02.svg" alt="Step 02" height="18" align="absmiddle" /> **Install System & Python Dependencies**

```bash
pip install -r requirements.txt
```

<img src="TdR_assets/readme_assets/step_03.svg" alt="Step 03" height="18" align="absmiddle" /> **Launch the Interactive Dashboard**

```bash
chmod +x run.sh
./run.sh
```

The interactive runner prompts for language selection (Catalan or English) and provides direct execution menus:

<p align="left">
  <img src="TdR_assets/readme_assets/glyph_prompt.svg" alt="Menu" height="18" align="absmiddle" />
  <strong>Quantum Computing:</strong> Brute force simulations and Bell state verifications (IBM Qiskit and Google Cirq).
</p>

<p align="left">
  <img src="TdR_assets/readme_assets/glyph_prompt.svg" alt="Menu" height="18" align="absmiddle" />
  <strong>Classical Computing:</strong> Classical C99 benchmarks and byte conversion tools.
</p>

<p align="left">
  <img src="TdR_assets/readme_assets/glyph_prompt.svg" alt="Menu" height="18" align="absmiddle" />
  <strong>Autonomous Robotics:</strong> Simon Flask daemon and servo diagnostic routines.
</p>

<p align="left">
  <img src="TdR_assets/readme_assets/glyph_prompt.svg" alt="Menu" height="18" align="absmiddle" />
  <strong>Auxiliary Scientific Web Tools:</strong> Local HTTP servers for QR Studio and APA Citation Engine.
</p>

<p align="left">
  <img src="TdR_assets/readme_assets/glyph_prompt.svg" alt="Menu" height="18" align="absmiddle" />
  <strong>Academic Monographs:</strong> Direct viewing of the complete 200-page research documents.
</p>

<div align="center">
  <img src="TdR_assets/readme_assets/divider.svg" alt="Divider" width="100%" />
</div>

## Academic Citation

If you cite or reference this research project or associated code in academic publications, please use the following BibTeX format:

```bibtex
@techreport{salas2026tdr,
  author       = {Raúl Salas Sahuquillo},
  title        = {Algorismes i arquitectures: una visió teòrico-pràctica des de l'arquitectura ARM fins a la supremacia quàntica},
  type         = {Treball De Recerca (TdR 1r - 2n BAT)},
  institution  = {Institut Narcís Oller},
  year         = {2026},
  month        = {May},
  address      = {Valls, Tarragona, Catalunya, Spain},
  note         = {Treball De Recerca (TdR 1r - 2n BAT). Supervised by Xavier Barberà. Complete 200-page editions available in Catalan and English.}
}
```

<div align="center">
  <img src="TdR_assets/readme_assets/divider.svg" alt="Divider" width="100%" />
</div>

## Visual Presentation
https://portfolio.raulsalas.com/tdr-presentacio/

## Grade
100/100 (:

## License

Copyright (c) 2026 Raúl Salas Sahuquillo. All Rights Reserved.  
Distributed under the terms of the **Raúl Private License v1.2 (RPL-v1.2)**.

This repository, code, and associated materials may be used, studied, and adapted provided that prominent and explicit credit and attribution is given to the author, **Raúl Salas Sahuquillo**.

Please note that external contributions and Pull Requests are **strictly not accepted**, as this repository constitutes a completed, archived academic research defense (Treball De Recerca). For full terms and conditions, consult the [LICENSE](LICENSE) file located in the project root.
