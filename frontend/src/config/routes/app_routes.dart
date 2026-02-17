import 'package:flutter/material.dart';

class AppRoutes {
  static const String home = '/';
  static const String login = '/login';
  static const String cadastro = '/cadastro';
  static const String inicial = '/inicial';
  static const String favoritos = '/favoritos';
  static const String perfil = '/perfil';
  static const String configuracoes = '/configuracoes';

  static Map<String, WidgetBuilder> getRoutes() {
    return {
      // home: (context) => const HomePage(),
      // login: (context) => const LoginPage(),
      // cadastro: (context) => const CadastroPage(),
      // inicial: (context) => const InicialPage(),
      // favoritos: (context) => const FavoritosPage(),
      // perfil: (context) => const PerfilPage(),
      // configuracoes: (context) => const ConfiguracoesPage(),
    };
  }
}
