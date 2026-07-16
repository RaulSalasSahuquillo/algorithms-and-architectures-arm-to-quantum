import 'package:flutter/material.dart';
import 'package:simon_app/screens/simon_intro.dart';

void main() {
  runApp(const MainApp());
}

class MainApp extends StatelessWidget {
  const MainApp({super.key});

  @override
  Widget build(BuildContext context) {
    return const MaterialApp(
      home: SimonIntro(),
    );
  }
}
