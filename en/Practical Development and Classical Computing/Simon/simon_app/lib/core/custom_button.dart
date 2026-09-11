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

class CustomButton extends StatelessWidget {
  final String label;
  final VoidCallback onPressed;

  const CustomButton({super.key, required this.label, required this.onPressed});

  @override
  Widget build(BuildContext context) {
    return ElevatedButton(
      style: AppTheme.elevatedButtonStyle,
      onPressed: onPressed,
      child: Text(label, style: AppTheme.buttonTextStyle),
    );
  }
}
