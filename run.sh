#!/usr/bin/env bash
# =============================================================================
# Copyright (c) 2026 Raúl Salas Sahuquillo. All Rights Reserved.
# Distributed under the terms of the Raúl Private License v1.2 (RPL-v1.2).
#
# This software and associated files are part of an external research project.
# Use, study, and adaptation are permitted provided that credit is given to
# the author (Raúl Salas Sahuquillo). External contributions and Pull Requests
# are strictly not accepted.
# For full terms and conditions, see the LICENSE file in the project root.
# =============================================================================

set -e

# Terminal Colors
C_RESET='\033[0m'
C_BOLD='\033[1m'
C_DIM='\033[2m'
C_CYAN='\033[38;5;45m'
C_BLUE='\033[38;5;33m'
C_GREEN='\033[38;5;42m'
C_YELLOW='\033[38;5;214m'
C_RED='\033[38;5;196m'
C_MAGENTA='\033[38;5;141m'

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LANG_CHOICE="ca"

print_banner() {
    clear
    echo -e "${C_CYAN}================================================================================${C_RESET}"
    echo -e "${C_BOLD}${C_BLUE}   TDR | ALGORISMES I ARQUITECTURES: D'ARM A LA SUPREMACIA QUÀNTICA   ${C_RESET}"
    echo -e "${C_DIM}   Autor: Raúl Salas Sahuquillo  |  Tutor: Xavier Barberà  |  2025-2026${C_RESET}"
    echo -e "${C_CYAN}================================================================================${C_RESET}"
    echo ""
}

select_language() {
    print_banner
    echo -e "${C_BOLD}Selecciona l'idioma del gestor / Select manager language:${C_RESET}"
    echo -e "  [1] Català (Predeterminat)"
    echo -e "  [2] English"
    echo ""
    read -rp "Opcio / Option [1-2] (default: 1): " lang_opt
    case "$lang_opt" in
        2) LANG_CHOICE="en" ;;
        *) LANG_CHOICE="ca" ;;
    esac
}

check_python() {
    if ! command -v python3 &> /dev/null; then
        echo -e "${C_RED}[ERROR] Python 3 no està instal·lat / is not installed.${C_RESET}"
        return 1
    fi
}

check_gcc() {
    if ! command -v gcc &> /dev/null; then
        echo -e "${C_RED}[ERROR] GCC no està instal·lat / is not installed.${C_RESET}"
        return 1
    fi
}

open_file() {
    local target="$1"
    if command -v xdg-open &> /dev/null; then
        xdg-open "$target" >/dev/null 2>&1 &
    elif command -v open &> /dev/null; then
        open "$target" >/dev/null 2>&1 &
    else
        echo -e "${C_YELLOW}Fitxer: $target${C_RESET}"
    fi
}

menu_quantum() {
    print_banner
    if [ "$LANG_CHOICE" = "ca" ]; then
        echo -e "${C_BOLD}${C_MAGENTA}--- COMPUTACIÓ QUÀNTICA I SIMULACIONS ---${C_RESET}"
        echo -e "  [1] Desencriptació Quàntica (Força Bruta: Clàssic vs Quàntic)"
        echo -e "  [2] Força Bruta Clàssica en C (Compilar i Executar)"
        echo -e "  [3] Estat de Bell Quàntic (Simulació amb Cirq)"
        echo -e "  [4] Estat de Bell Quàntic (Simulació amb Qiskit)"
        echo -e "  [0] Tornar al menú principal"
        echo ""
        read -rp "Selecciona una opció [0-4]: " q_opt
    else
        echo -e "${C_BOLD}${C_MAGENTA}--- QUANTUM COMPUTING AND SIMULATIONS ---${C_RESET}"
        echo -e "  [1] Quantum Decryption (Brute Force: Classical vs Quantum)"
        echo -e "  [2] Classical Brute Force in C (Compile and Run)"
        echo -e "  [3] Quantum Bell State (Cirq Simulation)"
        echo -e "  [4] Quantum Bell State (Qiskit Simulation)"
        echo -e "  [0] Return to main menu"
        echo ""
        read -rp "Select an option [0-4]: " q_opt
    fi

    case "$q_opt" in
        1)
            check_python
            if [ "$LANG_CHOICE" = "ca" ]; then
                python3 "$ROOT_DIR/ca/Computació Quàntica i Simulacions/Càlcul força bruta: Ordinadors clàssics vs. Ordinadors quàntics/desencriptacio_quantica.py"
            else
                python3 "$ROOT_DIR/en/Quantum Computing and Simulations/Brute Force Calculation: Classical vs Quantum Computers/quantum_decryption.py"
            fi
            ;;
        2)
            check_gcc
            local src_dir="$ROOT_DIR/ca/Computació Quàntica i Simulacions/Càlcul força bruta: Ordinadors clàssics vs. Ordinadors quàntics"
            [ "$LANG_CHOICE" = "en" ] && src_dir="$ROOT_DIR/en/Quantum Computing and Simulations/Brute Force Calculation: Classical vs Quantum Computers"
            local c_file="$src_dir/força_bruta.c"
            [ ! -f "$c_file" ] && c_file="$src_dir/brute_force.c"
            gcc -O3 "$c_file" -o /tmp/tdr_brute_force
            echo -e "${C_GREEN}[BUILD] Compilació completada amb èxit. Executant...${C_RESET}"
            /tmp/tdr_brute_force
            ;;
        3)
            check_python
            if [ "$LANG_CHOICE" = "ca" ]; then
                python3 "$ROOT_DIR/ca/Computació Quàntica i Simulacions/Llenguatges Quàntics: Estat de Bell/estat_de_bell(cirq).py"
            else
                python3 "$ROOT_DIR/en/Quantum Computing and Simulations/Quantum Languages: Bell State/bell_state(cirq).py"
            fi
            ;;
        4)
            check_python
            if [ "$LANG_CHOICE" = "ca" ]; then
                python3 "$ROOT_DIR/ca/Computació Quàntica i Simulacions/Llenguatges Quàntics: Estat de Bell/estat_de_bell(qiskit).py"
            else
                python3 "$ROOT_DIR/en/Quantum Computing and Simulations/Quantum Languages: Bell State/bell_state(qiskit).py"
            fi
            ;;
        0) return ;;
        *) echo -e "${C_RED}Opció no vàlida / Invalid option.${C_RESET}" ;;
    esac
    echo ""
    read -rp "Prem Enter per continuar..."
}

menu_classical_simon() {
    print_banner
    if [ "$LANG_CHOICE" = "ca" ]; then
        echo -e "${C_BOLD}${C_BLUE}--- COMPUTACIÓ CLÀSSICA I PROJECTE SIMON ---${C_RESET}"
        echo -e "  [1] Servidor Simon (Backend Flask + Visió per Computador)"
        echo -e "  [2] Conversió Valor Humà a Màquina (Python)"
        echo -e "  [3] Executable C Hello World (Compilar i Executar)"
        echo -e "  [4] Prova de Servos del Simon (Hardware)"
        echo -e "  [5] Prova de Botó del Simon (Hardware GPIO)"
        echo -e "  [6] Executar Flutter App del Simon (simon_app)"
        echo -e "  [0] Tornar al menú principal"
        echo ""
        read -rp "Selecciona una opció [0-6]: " c_opt
    else
        echo -e "${C_BOLD}${C_BLUE}--- CLASSICAL COMPUTING AND SIMON PROJECT ---${C_RESET}"
        echo -e "  [1] Simon Server (Flask Backend + Computer Vision)"
        echo -e "  [2] Human to Machine Value Conversion (Python)"
        echo -e "  [3] C Hello World (Compile and Run)"
        echo -e "  [4] Simon Servo Test (Hardware)"
        echo -e "  [5] Simon Button Test (Hardware GPIO)"
        echo -e "  [6] Run Simon Flutter App (simon_app)"
        echo -e "  [0] Return to main menu"
        echo ""
        read -rp "Select an option [0-6]: " c_opt
    fi

    case "$c_opt" in
        1)
            check_python
            local simon_path="$ROOT_DIR/ca/Desenvolupament Pràctic i Computació Clàssica/Simon"
            [ "$LANG_CHOICE" = "en" ] && simon_path="$ROOT_DIR/en/Practical Development and Classical Computing/Simon"
            echo -e "${C_GREEN}[INFO] Iniciant servidor Simon a http://0.0.0.0:5000 ...${C_RESET}"
            cd "$simon_path" && python3 simon.py
            ;;
        2)
            check_python
            if [ "$LANG_CHOICE" = "ca" ]; then
                python3 "$ROOT_DIR/ca/Desenvolupament Pràctic i Computació Clàssica/Python: Valor humà a computacional/huma_a_maquina.py"
            else
                python3 "$ROOT_DIR/en/Practical Development and Classical Computing/Python: Human to Computational Value/human_to_machine.py"
            fi
            ;;
        3)
            check_gcc
            local src_dir="$ROOT_DIR/ca/Desenvolupament Pràctic i Computació Clàssica/Els llenguatges dels ordinadors"
            [ "$LANG_CHOICE" = "en" ] && src_dir="$ROOT_DIR/en/Practical Development and Classical Computing/Computer Languages"
            gcc "$src_dir/Hello_World.c" -o /tmp/tdr_hello_world
            echo -e "${C_GREEN}[BUILD] Compilació completada. Executant Hello_World:${C_RESET}"
            /tmp/tdr_hello_world
            ;;
        4)
            check_python
            local simon_path="$ROOT_DIR/ca/Desenvolupament Pràctic i Computació Clàssica/Simon"
            [ "$LANG_CHOICE" = "en" ] && simon_path="$ROOT_DIR/en/Practical Development and Classical Computing/Simon"
            local script="$simon_path/prova-servo.py"
            [ ! -f "$script" ] && script="$simon_path/servo_test.py"
            python3 "$script"
            ;;
        5)
            check_python
            local simon_path="$ROOT_DIR/ca/Desenvolupament Pràctic i Computació Clàssica/Simon"
            [ "$LANG_CHOICE" = "en" ] && simon_path="$ROOT_DIR/en/Practical Development and Classical Computing/Simon"
            local script="$simon_path/prova-boto.py"
            [ ! -f "$script" ] && script="$simon_path/button_test.py"
            python3 "$script"
            ;;
        6)
            if ! command -v flutter &> /dev/null; then
                echo -e "${C_YELLOW}[INFO] Flutter no està al PATH. Consulta la documentació a simon_app per executar l'app mòbil.${C_RESET}"
            else
                local app_dir="$ROOT_DIR/ca/Desenvolupament Pràctic i Computació Clàssica/Simon/simon_app"
                [ "$LANG_CHOICE" = "en" ] && app_dir="$ROOT_DIR/en/Practical Development and Classical Computing/Simon/simon_app"
                cd "$app_dir" && flutter run
            fi
            ;;
        0) return ;;
        *) echo -e "${C_RED}Opció no vàlida / Invalid option.${C_RESET}" ;;
    esac
    echo ""
    read -rp "Prem Enter per continuar..."
}

menu_auxiliary() {
    print_banner
    if [ "$LANG_CHOICE" = "ca" ]; then
        echo -e "${C_BOLD}${C_GREEN}--- CÀLCULS I EINES AUXILIARS ---${C_RESET}"
        echo -e "  [1] Generador de Codis QR (QR Studio Web App)"
        echo -e "  [2] Citador APA (Aplicació Web Local)"
        echo -e "  [3] Densitat de Probabilitat Quàntica (Visualitzar PDF / LaTeX)"
        echo -e "  [0] Tornar al menú principal"
        echo ""
        read -rp "Selecciona una opció [0-3]: " a_opt
    else
        echo -e "${C_BOLD}${C_GREEN}--- AUXILIARY CALCULATIONS AND TOOLS ---${C_RESET}"
        echo -e "  [1] QR Code Generator (QR Studio Web App)"
        echo -e "  [2] APA Citation Generator (Local Web App)"
        echo -e "  [3] Quantum Probability Density (View PDF / LaTeX)"
        echo -e "  [0] Return to main menu"
        echo ""
        read -rp "Select an option [0-3]: " a_opt
    fi

    case "$a_opt" in
        1)
            local qr_dir="$ROOT_DIR/ca/Càlculs i Eines Auxiliars/Generador_QR"
            [ "$LANG_CHOICE" = "en" ] && qr_dir="$ROOT_DIR/en/Auxiliary Calculations and Tools/QR_Code_Generator"
            echo -e "${C_GREEN}[INFO] Obrint QR Studio al navegador... (Prem Ctrl+C per aturar)${C_RESET}"
            open_file "$qr_dir/index.html"
            cd "$qr_dir" && python3 -m http.server 8081
            ;;
        2)
            local apa_dir="$ROOT_DIR/ca/Càlculs i Eines Auxiliars/Citador_APA"
            [ "$LANG_CHOICE" = "en" ] && apa_dir="$ROOT_DIR/en/Auxiliary Calculations and Tools/APA_Citation_Generator"
            echo -e "${C_GREEN}[INFO] Obrint Citador APA al navegador... (Prem Ctrl+C per aturar)${C_RESET}"
            open_file "$apa_dir/index.html"
            cd "$apa_dir" && python3 -m http.server 8082
            ;;
        3)
            local pdf_path="$ROOT_DIR/ca/Càlculs i Eines Auxiliars/LaTeX per la projecció en pdf de la Densitat de Probabilitat/main.pdf"
            [ "$LANG_CHOICE" = "en" ] && pdf_path="$ROOT_DIR/en/Auxiliary Calculations and Tools/LaTeX for Probability Density PDF Projection/main.pdf"
            [ ! -f "$pdf_path" ] && pdf_path="$ROOT_DIR/ca/Càlculs i Eines Auxiliars/LaTeX per la projecció en pdf de la Densitat de Probabilitat/main.pdf"
            echo -e "${C_GREEN}[INFO] Obrint gràfica de Densitat de Probabilitat...${C_RESET}"
            open_file "$pdf_path"
            ;;
        0) return ;;
        *) echo -e "${C_RED}Opció no vàlida / Invalid option.${C_RESET}" ;;
    esac
    echo ""
    read -rp "Prem Enter per continuar..."
}

menu_documents() {
    print_banner
    if [ "$LANG_CHOICE" = "ca" ]; then
        echo -e "${C_BOLD}${C_YELLOW}--- MEMÒRIA I DOCUMENTS DEL TDR ---${C_RESET}"
        echo -e "  [1] Obrir Treball de Recerca (PDF complet en Català)"
        echo -e "  [2] Obrir Research Project (PDF complet en Anglès)"
        echo -e "  [3] Veure README del projecte"
        echo -e "  [0] Tornar al menú principal"
        echo ""
        read -rp "Selecciona una opció [0-3]: " d_opt
    else
        echo -e "${C_BOLD}${C_YELLOW}--- TREBALL DE RECERCA (TdR 1r - 2n BAT) DOCUMENTS ---${C_RESET}"
        echo -e "  [1] Open Treball De Recerca (Full Catalan PDF)"
        echo -e "  [2] Open Treball De Recerca (Full English PDF)"
        echo -e "  [3] View Project README"
        echo -e "  [0] Return to main menu"
        echo ""
        read -rp "Select an option [0-3]: " d_opt
    fi

    case "$d_opt" in
        1)
            local pdf_ca="$ROOT_DIR/ca/TDR _ Algorismes i arquitectures_ una visió teòrico-pràctica des de l’arquitectura ARM fins a la supremacia quàntica - Raúl Salas Sahuquillo.pdf"
            echo -e "${C_GREEN}[INFO] Obrint document complet en català...${C_RESET}"
            open_file "$pdf_ca"
            ;;
        2)
            local pdf_en="$ROOT_DIR/en/TDR _ Algorithms and Architectures_ A Theoretical-Practical Perspective from ARM Architecture to Quantum Supremacy - Raúl Salas Sahuquillo.pdf"
            echo -e "${C_GREEN}[INFO] Opening complete document in English...${C_RESET}"
            open_file "$pdf_en"
            ;;
        3)
            open_file "$ROOT_DIR/README.md"
            ;;
        0) return ;;
        *) echo -e "${C_RED}Opció no vàlida / Invalid option.${C_RESET}" ;;
    esac
    echo ""
    read -rp "Prem Enter per continuar..."
}

menu_dependencies() {
    print_banner
    echo -e "${C_BOLD}${C_CYAN}--- DEPENDÈNCIES / DEPENDENCIES ---${C_RESET}"
    echo -e "Instal·lant dependències des de requirements.txt..."
    python3 -m pip install -r "$ROOT_DIR/requirements.txt"
    echo -e "${C_GREEN}[OK] Dependències instal·lades correctament.${C_RESET}"
    echo ""
    read -rp "Prem Enter per continuar..."
}

main_menu() {
    while true; do
        print_banner
        if [ "$LANG_CHOICE" = "ca" ]; then
            echo -e "${C_BOLD}Menú Principal:${C_RESET}"
            echo -e "  ${C_MAGENTA}[1] Computació Quàntica i Simulacions${C_RESET}"
            echo -e "  ${C_BLUE}[2] Computació Clàssica i Simon (Servidor, App, Hardware)${C_RESET}"
            echo -e "  ${C_GREEN}[3] Càlculs i Eines Auxiliars (QR Studio, Citador APA, LaTeX)${C_RESET}"
            echo -e "  ${C_YELLOW}[4] Memòria i Documents del Treball de Recerca (PDFs)${C_RESET}"
            echo -e "  ${C_CYAN}[5] Instal·lar Dependències de Python${C_RESET}"
            echo -e "  [L] Canviar idioma / Switch language (Actual: Català)"
            echo -e "  [0] Sortir"
            echo ""
            read -rp "Tria una opció [0-5, L]: " main_opt
        else
            echo -e "${C_BOLD}Main Menu:${C_RESET}"
            echo -e "  ${C_MAGENTA}[1] Quantum Computing and Simulations${C_RESET}"
            echo -e "  ${C_BLUE}[2] Classical Computing and Simon (Server, App, Hardware)${C_RESET}"
            echo -e "  ${C_GREEN}[3] Auxiliary Calculations and Tools (QR Studio, APA Citation, LaTeX)${C_RESET}"
            echo -e "  ${C_YELLOW}[4] Treball De Recerca (TdR 1r - 2n BAT) PDFs${C_RESET}"
            echo -e "  ${C_CYAN}[5] Install Python Dependencies${C_RESET}"
            echo -e "  [L] Canviar idioma / Switch language (Current: English)"
            echo -e "  [0] Exit"
            echo ""
            read -rp "Choose an option [0-5, L]: " main_opt
        fi

        case "$main_opt" in
            1) menu_quantum ;;
            2) menu_classical_simon ;;
            3) menu_auxiliary ;;
            4) menu_documents ;;
            5) menu_dependencies ;;
            [lL]) select_language ;;
            0)
                echo -e "${C_GREEN}Gràcies per utilitzar el projecte TDR! / Thank you!${C_RESET}"
                exit 0
                ;;
            *)
                echo -e "${C_RED}Opció no vàlida / Invalid option.${C_RESET}"
                sleep 1
                ;;
        esac
    done
}

chmod +x "$0"
select_language
main_menu
