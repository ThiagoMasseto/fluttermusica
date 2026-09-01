import 'package:flutter/material.dart';

void main() {
  runApp(const MeuApp());
}

class MeuApp extends StatelessWidget {
  const MeuApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'App de Músicas',
      debugShowCheckedModeBanner: false,
      home: Scaffold(
        appBar: AppBar(
          title: const Text('Músicas API - Etapa 1'),
          backgroundColor: Colors.blue,
        ),
        body: const Center(
          child: Text(
            'Nenhuma interface gráfica exigida nesta etapa.\nAbra o terminal e rode "flutter test".',
            textAlign: TextAlign.center,
            style: TextStyle(fontSize: 16),
          ),
        ),
      ),
    );
  }
}
