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
