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
    // The password we want to decrypt
    char password[] = "AAB8X"; 
    char dictionary[] = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789";
    int base = strlen(dictionary);
    // Configure the maximum length we want to attempt
    int max_length = 5; 
    long total_attempts = 0;
    bool found = false;

    printf("Starting incremental brute force (Variable length)...\n");
    printf("Maximum target: %d characters\n\n", max_length);

    clock_t start_time = clock();

    // Outer loop: Controls the word length (from 1 up to max_length)
    for (int len = 1; len <= max_length && !found; len++) {
        // Array to store the position (index) of each character in the dictionary
        int indexes[10] = {0}; 
        char attempt[11] = {0}; // +1 for the '\0'

        // Initialize the test word with 'A's according to the current length
        for(int i = 0; i < len; i++) {
            attempt[i] = dictionary[0];
        }
        attempt[len] = '\0';

        // Infinite loop that we break when all combinations of this length are exhausted
        while (!found) {
            total_attempts++;
            // Print the current length and what we are testing
            printf("Testing [%d chars]: %s \r", len, attempt);

            // Check if the current attempt matches the full password
            if (strcmp(attempt, password) == 0) {
                found = true;
                break;
            }

            // ODOMETER LOGIC
            int pos = len - 1; // Start turning the "wheel" from the last character
            
            while (pos >= 0) {
                indexes[pos]++; // Advance one letter
                
                if (indexes[pos] < base) {
                    // If we haven't reached the end of the alphabet, update the letter and break
                    attempt[pos] = dictionary[indexes[pos]];
                    break;
                } else {
                    // If we reach the end ('9'), wrap around to 'A' and move to the left wheel
                    indexes[pos] = 0;
                    attempt[pos] = dictionary[0];
                    pos--;
                }
            }

            // If the position drops below 0, it means the leftmost wheel
            // has completed a full rotation. We have exhausted this length
            if (pos < 0) {
                break; 
            }
        }
    }

    clock_t end_time = clock();
    double total_time = (double)(end_time - start_time) / CLOCKS_PER_SEC;

    // Clear the line and show results
    printf("\n\n=== ACCESS GRANTED ===                                  \n");
    if (found) {
        printf("Password cracked: %s\n", password);
    } else {
        printf("Password not found within the range of %d characters.\n", max_length);
    }
    printf("Total attempts: %ld\n", total_attempts);
    printf("Time elapsed: %.2f seconds\n", total_time);

    return 0;
}
