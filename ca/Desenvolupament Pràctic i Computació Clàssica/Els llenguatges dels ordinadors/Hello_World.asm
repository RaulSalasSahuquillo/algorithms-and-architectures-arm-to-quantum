; -*- coding: utf-8 -*-
; =============================================================================
; Copyright (c) 2026 Raúl Salas Sahuquillo. All Rights Reserved.
; Distributed under the terms of the Raúl Private License v1.2 (RPL-v1.2).
;
; This software and associated files are part of an external research project.
; Use, study, and adaptation are permitted provided that credit is given to
; the author (Raúl Salas Sahuquillo). External contributions and Pull Requests
; are strictly not accepted.
; For full terms and conditions, see the LICENSE file in the project root.
; =============================================================================

global _start

section .data
   ; Definim les dades constants que es guardaran a la memòria
   missatge db 'Hello, World!', 10  ; El text i el caràcter '10' (un salt de línia)
   longitud equ $ - missatge        ; Calcula automàticament la longitud del text

section .text
_start:
   ; Imprimir per pantalla 
   mov rax, 1          ; Carrega al registre RAX el codi 1 (sys_write: escriure)
   mov rdi, 1          ; Carrega al registre RDI el codi 1 (stdout: pantalla)
   mov rsi, missatge   ; Carrega al registre RSI l'adreça de memòria del text
   mov rdx, longitud   ; Carrega al registre RDX el nombre de bytes a escriure
   syscall             ; Crida al Kernel de Linux perquè executi l'acció

   ; Sortir del programa netament
   mov rax, 60         ; Carrega al registre RAX el codi 60 (sys_exit: sortir)
   mov rdi, 0          ; Carrega al registre RDI el codi 0 (sortida sense errors)
   syscall             ; Crida al Kernel per finalitzar el procés
