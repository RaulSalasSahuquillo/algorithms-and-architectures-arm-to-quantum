import 'package:flutter/material.dart';

class AppTheme {
  AppTheme._();

  static Gradient get mainGradient => const LinearGradient(
        begin: Alignment.topLeft,
        end: Alignment.bottomRight,
        colors: [Color(0xFF0F2027), Color(0xFF203A43), Color(0xFF2C5364)],
      );

  static BoxDecoration get backgroundDecoration => BoxDecoration(gradient: mainGradient);

  static TextStyle get titleStyle => const TextStyle(
        color: Colors.white,
        fontSize: 44,
        fontWeight: FontWeight.w700,
        letterSpacing: 1.2,
        shadows: [
          Shadow(offset: Offset(0, 4), blurRadius: 8, color: Colors.black45),
        ],
      );

  static TextStyle get captionStyle => const TextStyle(color: Colors.white70, fontSize: 14, fontWeight: FontWeight.w600);

  static TextStyle get buttonTextStyle => const TextStyle(fontSize: 18, fontWeight: FontWeight.w700);

  static ButtonStyle get elevatedButtonStyle => ElevatedButton.styleFrom(
        backgroundColor: Colors.white,
        foregroundColor: Colors.black87,
        padding: const EdgeInsets.symmetric(horizontal: 36, vertical: 14),
        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(30)),
        elevation: 6,
      );

  static AppBarTheme get appBarTheme => const AppBarTheme(
        backgroundColor: Color(0xFF203A43),
        titleTextStyle: TextStyle(fontSize: 20, fontWeight: FontWeight.w700),
      );
}
