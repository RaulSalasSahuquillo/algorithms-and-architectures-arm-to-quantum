/*
# -*- coding: utf-8 -*-
# ==============================================================================
# Copyright (c) 2026 Raúl Salas Sahuquillo. All Rights Reserved.
# Distributed under the terms of the Raúl Private License v1.1 (RPL-v1.1).
#
# This software and associated files are part of an external research project.
# Inspection, review, and educational use are permitted. Commercial use,
# independent modifications, or external forks are strictly prohibited without
# prior discussion and explicit written consent from the Copyright Holder.
#
# Contributions must be submitted via Pull Requests to the original repository.
# For full terms and conditions, see the LICENSE file in the project root.
# ==============================================================================
*/

#include <stdio.h>
#include <string.h>
#include <time.h>
#include <stdbool.h>
int main() {
    // La contrasenya que volem desxifrar
    char contrasenya[] = "AAB8X"; 
    char diccionari[] = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789";
    int base = strlen(diccionari);
    // Configurem fins a quina longitud màxima volem intentar
    int longitud_maxima = 5; 
    long intents_totals = 0;
    bool trobat = false;
    printf("Iniciant forca bruta incremental (Longitud variable)...\n");
    printf("Objectiu maxim: %d caracters\n\n", longitud_maxima);
    clock_t temps_inici = clock();
    // Bucle extern: Controla la longitud de la paraula (d'1 fins a longitud_maxima)
    for (int len = 1; len <= longitud_maxima && !trobat; len++) {
        // Array per guardar la posició (índex) de cada caràcter al diccionari
        int indexs[10] = {0}; 
        char intent[11] = {0}; // +1 per al '\0'
        // Inicialitzem la paraula de prova amb 'A's segons la longitud actual
        for(int i = 0; i < len; i++) {
            intent[i] = diccionari[0];
        }
        intent[len] = '\0';
        // Bucle infinit que trenquem quan s'esgoten les combinacions d'aquesta longitud
        while (!trobat) {
            intents_totals++;
            // imprimim la longitud actual i el que estem provant
            printf("Provant [%d chars]: %s \r", len, intent);
            // Comprovem si l'intent actual coincideix amb la contrasenya completa
            if (strcmp(intent, contrasenya) == 0) {
                trobat = true;
                break;
            }
            // LÒGICA DE COMPTAQUILÒMETRES
            int pos = len - 1; // Comencem a girar la "roda" per l'últim caràcter
            
            while (pos >= 0) {
                indexs[pos]++; // Avancem una lletra                if (indexs[pos] < base) {
                    // Si no hem arribat al final de l'abecedari, actualitzem la lletra i parem
                    intent[pos] = diccionari[indexs[pos]];
                    break;
                } else {
                    // Si arribem al final ('9'), tornem a la 'A' i passem a la roda esquerra
                    indexs[pos] = 0;
                    intent[pos] = diccionari[0];
                    pos--;
                }
            }
            // Si la posició cau per sota de 0, significa que la roda més a l'esquerra
            // ha donat la volta completa. Hem esgotat aquesta longitud
            if (pos < 0) {
                break; 
            }
        }
    clock_t temps_fi = clock();
    double temps_total = (double)(temps_fi - temps_inici) / CLOCKS_PER_SEC;
    // Netegem la línia i mostrem els resultats
    printf("\n\n=== ACCES CONCEDIT ===                                  \n");
    if (trobat) {
        printf("Contrasenya descoberta: %s\n", contrasenya);
    } else {
        printf("Contrasenya no trobada en el rang de %d caracters.\n", longitud_maxima);
    }
    printf("Intents totals: %ld\n", intents_totals);
    printf("Temps transcorregut: %.2f segons\n", temps_total);
    return 0;
}


