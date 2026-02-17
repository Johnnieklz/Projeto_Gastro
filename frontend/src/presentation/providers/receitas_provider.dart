import 'package:flutter/material.dart';

class ReceitasProvider extends ChangeNotifier {
  List<dynamic> _receitas = [];
  bool _isLoading = false;
  String? _erro;

  List<dynamic> get receitas => _receitas;
  bool get isLoading => _isLoading;
  String? get erro => _erro;

  Future<void> carregarReceitas() async {
    _isLoading = true;
    notifyListeners();

    try {
      // TODO: Implementar chamada à API
      _erro = null;
    } catch (e) {
      _erro = 'Erro ao carregar receitas';
    }

    _isLoading = false;
    notifyListeners();
  }

  Future<void> adicionarFavorito(String receitaId) async {
    try {
      // TODO: Implementar chamada à API
      carregarReceitas();
    } catch (e) {
      _erro = 'Erro ao salvar favorito';
      notifyListeners();
    }
  }

  Future<void> removerFavorito(String receitaId) async {
    try {
      // TODO: Implementar chamada à API
      carregarReceitas();
    } catch (e) {
      _erro = 'Erro ao remover favorito';
      notifyListeners();
    }
  }
}
