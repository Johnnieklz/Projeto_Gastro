class AppConstants {
  // API
  static const String apiBaseUrl = 'http://localhost:5000/api';
  static const Duration connectionTimeout = Duration(seconds: 30);
  static const Duration receiveTimeout = Duration(seconds: 30);

  // Endpoints
  static const String endpointReceitas = '/receitas';
  static const String endpointAuth = '/auth';
  static const String endpointFavoritos = '/favoritos';
  static const String endpointUsuarios = '/usuarios';

  // Storage Keys
  static const String keyToken = 'auth_token';
  static const String keyUsuario = 'usuario';
  static const String keyFavoritos = 'favoritos';

  // App Info
  static const String appName = 'Projeto Gastronomia';
  static const String appVersion = '1.0.0';
}
