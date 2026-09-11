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
   ; Define the constant data to store in memory
   missatge db 'Hello, World!', 10  ; The text and character '10' (a newline)
   longitud equ $ - missatge        ; Automatically calculates the text length

section .text
_start:
   ; Print to screen
   mov rax, 1          ; Load code 1 into RAX register (sys_write: write)
   mov rdi, 1          ; Load code 1 into RDI register (stdout: screen)
   mov rsi, missatge   ; Load the memory address of the text into RSI
   mov rdx, longitud   ; Load the number of bytes to write into RDX
   syscall             ; Call the Linux Kernel to execute the action

   ; Exit the program cleanly
   mov rax, 60         ; Load code 60 into RAX register (sys_exit: exit)
   mov rdi, 0          ; Load code 0 into RDI register (exit with no errors)
   syscall             ; Call the Kernel to terminate the process
