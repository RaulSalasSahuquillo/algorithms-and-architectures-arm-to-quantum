import 'dart:async';
import 'dart:convert';
import 'package:flutter/material.dart';
import 'package:http/http.dart' as http;
import 'package:simon_app/core/app_theme.dart';

const String computerIp = '10.150.104.100';

class NextScreen extends StatefulWidget {
  const NextScreen({super.key});

  @override
  State<NextScreen> createState() => _NextScreenState();
}

class _NextScreenState extends State<NextScreen> {
  late final Stream<Map<String, dynamic>> _dataStream;

  @override
  void initState() {
    super.initState();
    _dataStream = Stream.periodic(const Duration(milliseconds: 500))
        .asyncMap((_) => _fetchData());
  }

  Future<Map<String, dynamic>> _fetchData() async {
    try {
      final url = Uri.parse('http://$computerIp:5000/get_estat');
      final response = await http.get(url).timeout(const Duration(seconds: 2));

      if (response.statusCode == 200) {
        return json.decode(response.body) as Map<String, dynamic>;
      } else {
        throw Exception('Error del servidor: ${response.statusCode}');
      }
    } catch (e) {
      throw Exception('Error de connexió: $e');
    }
  }

  Future<void> _moureServos() async {
    try {
      final url = Uri.parse('http://$computerIp:5000/actuar1');
      final response = await http.get(url).timeout(const Duration(seconds: 3));

      if (mounted) {
        if (response.statusCode == 200) {
          ScaffoldMessenger.of(context).showSnackBar(
            const SnackBar(
              content: Text('Servos moguts correctament!'),
              backgroundColor: Colors.green,
            ),
          );
        } else {
          ScaffoldMessenger.of(context).showSnackBar(
            SnackBar(
              content: Text('Error del servidor en moure els servos: ${response.statusCode}'),
              backgroundColor: Colors.red,
            ),
          );
        }
      }
    } catch (e) {
      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(
            content: Text('Error de connexió: $e'),
            backgroundColor: Colors.red,
          ),
        );
      }
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Controlador'),
        backgroundColor: AppTheme.appBarTheme.backgroundColor,
        titleTextStyle: AppTheme.appBarTheme.titleTextStyle,
      ),
      body: StreamBuilder<Map<String, dynamic>>(
        stream: _dataStream,
        builder: (context, snapshot) {
          if (snapshot.connectionState == ConnectionState.waiting && !snapshot.hasData) {
            return const Center(child: CircularProgressIndicator());
          }

          if (snapshot.hasError) {
            return Center(
              child: Padding(
                padding: const EdgeInsets.all(16.0),
                child: Text(
                  'Error en carregar les dades:\n${snapshot.error}',
                  textAlign: TextAlign.center,
                  style: const TextStyle(color: Colors.red, fontSize: 16),
                ),
              ),
            );
          }

          if (!snapshot.hasData) {
            return const Center(child: Text('No hi ha dades disponibles'));
          }

          final data = snapshot.data!;
          final sequencia = data['sequencia'] as List<dynamic>? ?? [];
          final ultim = data['ultim'] ?? 'Cap';
          final total = data['total'] ?? 0;
          final movent = data['movent'] as bool? ?? false;

          return Padding(
            padding: const EdgeInsets.all(16.0),
            child: ListView(
              children: [
                _buildStatusCard(
                  title: 'Estat del Simon',
                  icon: Icons.gamepad,
                  color: Colors.blue,
                  child: Column(
                    children: [
                      _buildDataRow('Moviment Actiu:', movent ? 'SÍ' : 'NO',
                          valueColor: movent ? Colors.green : Colors.red),
                      const Divider(),
                      _buildDataRow('Puntuació Total:', '$total'),
                      const Divider(),
                      _buildDataRow('Últim Color:', '$ultim',
                          valueColor: _getColorForName(ultim.toString())),
                    ],
                  ),
                ),
                const SizedBox(height: 16),
                _buildStatusCard(
                  title: 'Seqüència Actual',
                  icon: Icons.color_lens_sharp,
                  color: Colors.orange,
                  child: sequencia.isEmpty
                      ? const Padding(
                    padding: EdgeInsets.symmetric(vertical: 8.0),
                    child: Text('La seqüència està buida',
                        style: TextStyle(fontStyle: FontStyle.italic)),
                  )
                      : Wrap(
                    spacing: 8.0,
                    runSpacing: 4.0,
                    children: sequencia.map((colorName) {
                      return Chip(
                        backgroundColor: _getColorForName(colorName.toString())
                            .withOpacity(0.2),
                        side: BorderSide(
                            color: _getColorForName(colorName.toString())),
                        label: Text(
                          colorName.toString(),
                          style: TextStyle(
                            fontWeight: FontWeight.bold,
                            color: _getColorForName(colorName.toString()),
                          ),
                        ),
                      );
                    }).toList(),
                  ),
                ),
                const SizedBox(height: 32),

                // Botó per moure els servos
                ElevatedButton.icon(
                  onPressed: _moureServos,
                  icon: const Icon(Icons.settings_remote, size: 28),
                  label: const Text('Moure Servos'),
                  style: ElevatedButton.styleFrom(
                    padding: const EdgeInsets.symmetric(vertical: 16),
                    textStyle: const TextStyle(fontSize: 18, fontWeight: FontWeight.bold),
                  ),
                ),
              ],
            ),
          );
        },
      ),
    );
  }

  Widget _buildStatusCard({
    required String title,
    required IconData icon,
    required Color color,
    required Widget child,
  }) {
    return Card(
      elevation: 4,
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
      child: Padding(
        padding: const EdgeInsets.all(16.0),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Row(
              children: [
                Icon(icon, color: color),
                const SizedBox(width: 8),
                Text(
                  title,
                  style: TextStyle(
                      fontSize: 18, fontWeight: FontWeight.bold, color: color),
                ),
              ],
            ),
            const SizedBox(height: 16),
            child,
          ],
        ),
      ),
    );
  }

  Widget _buildDataRow(String label, String value, {Color? valueColor}) {
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 6.0),
      child: Row(
        mainAxisAlignment: MainAxisAlignment.spaceBetween,
        children: [
          Text(label,
              style: const TextStyle(fontSize: 16, fontWeight: FontWeight.w500)),
          Text(
            value,
            style: TextStyle(
              fontSize: 16,
              fontWeight: FontWeight.bold,
              color: valueColor ?? Colors.black,
            ),
          ),
        ],
      ),
    );
  }

  Color _getColorForName(String name) {
    switch (name.toLowerCase()) {
      case 'vermell':
      case 'rojo':
      case 'red':
        return Colors.red;
      case 'blau':
      case 'azul':
      case 'blue':
        return Colors.blue;
      case 'verd':
      case 'verde':
      case 'green':
        return Colors.green;
      case 'groc':
      case 'amarillo':
      case 'yellow':
        return Colors.amber;
      default:
        return Colors.grey;
    }
  }
}