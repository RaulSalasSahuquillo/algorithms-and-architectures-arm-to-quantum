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

import 'package:flutter/material.dart';
import 'package:simon_app/core/app_theme.dart';
import 'package:simon_app/core/custom_button.dart';
import 'package:simon_app/screens/next_screen.dart';

class SimonIntro extends StatelessWidget {
  const SimonIntro({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: Container(
        width: double.infinity,
        decoration: AppTheme.backgroundDecoration,
        child: SafeArea(
          child: Padding(
            padding: const EdgeInsets.symmetric(horizontal: 24.0),
            child: Column(
              mainAxisAlignment: MainAxisAlignment.center,
              crossAxisAlignment: CrossAxisAlignment.center,
              children: [
                Text('SIMON APP TdR', textAlign: TextAlign.center, style: AppTheme.titleStyle),

                const SizedBox(height: 28),

                ClipRRect(
                  borderRadius: BorderRadius.circular(20),
                  child: Container(
                    color: Colors.white24,
                    padding: const EdgeInsets.all(12),
                    child: Image.asset('assets/images/SimonImage.png', height: 200, fit: BoxFit.contain),
                  ),
                ),

                const SizedBox(height: 20),

                Text('© Raúl Salas Sahuquillo', style: AppTheme.captionStyle),

                const SizedBox(height: 32),

                CustomButton(
                  label: 'Començar',
                  onPressed: () {
                    Navigator.of(context).push(MaterialPageRoute(builder: (_) => const NextScreen()));
                  },
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}