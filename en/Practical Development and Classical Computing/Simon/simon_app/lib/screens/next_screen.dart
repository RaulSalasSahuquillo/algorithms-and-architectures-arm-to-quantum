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

import 'dart:async';
import 'dart:convert';
import 'package:flutter/material.dart';
import 'package:http/http.dart' as http;
import 'package:simon_app/core/app_theme.dart';

class NextScreen extends StatefulWidget {
  const NextScreen({super.key});

  @override
  State<NextScreen> createState() => _NextScreenState();
}

class _NextScreenState extends State<NextScreen> {
  String computerIp = '172.19.217.25';
  late Stream<Map<String, dynamic>> _dataStream;

  @override
  void initState() {
    super.initState();
    _initStream();
  }

  void _initStream() {
    _dataStream = Stream.periodic(const Duration(milliseconds: 500))
        .asyncMap((_) => _fetchData());
  }

  Future<Map<String, dynamic>> _fetchData() async {
    try {
      final url = Uri.parse('http://$computerIp:5000/get_estat');
      final response = await http.get(url).timeout(const Duration(seconds: 3));

      if (response.statusCode == 200) {
        return json.decode(response.body) as Map<String, dynamic>;
      } else {
        throw Exception('Server error: ${response.statusCode}');
      }
    } catch (e) {
      throw Exception('Connection error: $e');
    }
  }

  Future<void> _moveServos() async {
    try {
      final url = Uri.parse('http://$computerIp:5000/actuar');
      final response = await http.post(url).timeout(const Duration(seconds: 4));

      if (mounted) {
        if (response.statusCode == 200) {
          final body = json.decode(response.body);
          ScaffoldMessenger.of(context).showSnackBar(
            SnackBar(
              content: Text(body['status'] ?? 'Servos moved successfully!'),
              backgroundColor: Colors.green,
            ),
          );
        } else {
          ScaffoldMessenger.of(context).showSnackBar(
            SnackBar(
              content: Text('Server error moving servos: ${response.statusCode}'),
              backgroundColor: Colors.red,
            ),
          );
        }
      }
    } catch (e) {
      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(
            content: Text('Connection error: $e'),
            backgroundColor: Colors.red,
          ),
        );
      }
    }
  }

  void _changeIpDialog() {
    final controller = TextEditingController(text: computerIp);
    showDialog(
      context: context,
      builder: (context) => AlertDialog(
        title: const Text('Configure Pi IP'),
        content: TextField(
          controller: controller,
          decoration: const InputDecoration(
            hintText: 'e.g.: 172.19.217.25',
            labelText: 'IP Address',
          ),
          keyboardType: TextInputType.text,
        ),
        actions: [
          TextButton(
            onPressed: () => Navigator.pop(context),
            child: const Text('Cancel'),
          ),
          ElevatedButton(
            onPressed: () {
              final newIp = controller.text.trim();
              if (newIp.isNotEmpty) {
                setState(() {
                  computerIp = newIp;
                  _initStream();
                });
              }
              Navigator.pop(context);
            },
            child: const Text('Save'),
          ),
        ],
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Controller'),
        backgroundColor: AppTheme.appBarTheme.backgroundColor,
        titleTextStyle: AppTheme.appBarTheme.titleTextStyle,
        actions: [
          IconButton(
            icon: const Icon(Icons.settings_ethernet),
            onPressed: _changeIpDialog,
            tooltip: 'Change IP',
          ),
        ],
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
                child: Column(
                  mainAxisSize: MainAxisSize.min,
                  children: [
                    Text(
                      'Error loading data:\n${snapshot.error}',
                      textAlign: TextAlign.center,
                      style: const TextStyle(color: Colors.red, fontSize: 16),
                    ),
                    const SizedBox(height: 16),
                    ElevatedButton.icon(
                      onPressed: _changeIpDialog,
                      icon: const Icon(Icons.edit),
                      label: const Text('Adjust IP'),
                    ),
                  ],
                ),
              ),
            );
          }

          if (!snapshot.hasData) {
            return const Center(child: Text('No data available'));
          }

          final data = snapshot.data!;
          final sequencia = data['sequencia'] as List<dynamic>? ?? [];
          final ultim = data['ultim'] ?? 'None';
          final total = data['total'] ?? 0;
          final movent = data['movent'] as bool? ?? false;

          return Padding(
            padding: const EdgeInsets.all(16.0),
            child: ListView(
              children: [
                _buildStatusCard(
                  title: 'Simon Status',
                  icon: Icons.gamepad,
                  color: Colors.blue,
                  child: Column(
                    children: [
                      _buildDataRow(
                        'Active Movement:',
                        movent ? 'YES' : 'NO',
                        valueColor: movent ? Colors.green : Colors.red,
                      ),
                      const Divider(),
                      _buildDataRow('Total Score:', '$total'),
                      const Divider(),
                      _buildDataRow(
                        'Last Color:',
                        _translateColorName('$ultim'),
                        valueColor: _getColorForName(ultim.toString()),
                      ),
                    ],
                  ),
                ),
                const SizedBox(height: 16),
                _buildStatusCard(
                  title: 'Current Sequence',
                  icon: Icons.color_lens_sharp,
                  color: Colors.orange,
                  child: sequencia.isEmpty
                      ? const Padding(
                          padding: EdgeInsets.symmetric(vertical: 8.0),
                          child: Text(
                            'The sequence is empty',
                            style: TextStyle(fontStyle: FontStyle.italic),
                          ),
                        )
                      : Wrap(
                          spacing: 8.0,
                          runSpacing: 4.0,
                          children: sequencia.map((colorName) {
                            final colorStr = colorName.toString();
                            return Chip(
                              backgroundColor: _getColorForName(colorStr).withOpacity(0.2),
                              side: BorderSide(
                                color: _getColorForName(colorStr),
                              ),
                              label: Text(
                                _translateColorName(colorStr),
                                style: TextStyle(
                                  fontWeight: FontWeight.bold,
                                  color: _getColorForName(colorStr),
                                ),
                              ),
                            );
                          }).toList(),
                        ),
                ),
                const SizedBox(height: 32),
                ElevatedButton.icon(
                  onPressed: movent ? null : _moveServos,
                  icon: const Icon(Icons.settings_remote, size: 28),
                  label: Text(movent ? 'Moving servos...' : 'Move Servos'),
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
                    fontSize: 18,
                    fontWeight: FontWeight.bold,
                    color: color,
                  ),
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
          Text(
            label,
            style: const TextStyle(fontSize: 16, fontWeight: FontWeight.w500),
          ),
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

  String _translateColorName(String name) {
    switch (name.toLowerCase()) {
      case 'vermell':
      case 'rojo':
        return 'Red';
      case 'blau':
      case 'azul':
        return 'Blue';
      case 'verd':
      case 'verde':
        return 'Green';
      case 'groc':
      case 'amarillo':
        return 'Yellow';
      case 'cap':
      case 'ninguno':
        return 'None';
      default:
        return name;
    }
  }
}
