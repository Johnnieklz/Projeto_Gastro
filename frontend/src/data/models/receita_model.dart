import 'package:equatable/equatable.dart';

class ReceitaModel extends Equatable {
  final String id;
  final String titulo;
  final String descricao;
  final String imagem;
  final double rating;
  final int tempoPreparacao;
  final List<String> ingredientes;
  final List<String> modoPreparo;
  final String categoria;
  final bool isFavorito;

  const ReceitaModel({
    required this.id,
    required this.titulo,
    required this.descricao,
    required this.imagem,
    required this.rating,
    required this.tempoPreparacao,
    required this.ingredientes,
    required this.modoPreparo,
    required this.categoria,
    this.isFavorito = false,
  });

  factory ReceitaModel.fromJson(Map<String, dynamic> json) {
    return ReceitaModel(
      id: json['id'] as String,
      titulo: json['titulo'] as String,
      descricao: json['descricao'] as String,
      imagem: json['imagem'] as String,
      rating: (json['rating'] as num).toDouble(),
      tempoPreparacao: json['tempo_preparacao'] as int,
      ingredientes: List<String>.from(json['ingredientes'] as List),
      modoPreparo: List<String>.from(json['modo_preparo'] as List),
      categoria: json['categoria'] as String,
      isFavorito: json['is_favorito'] as bool? ?? false,
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'id': id,
      'titulo': titulo,
      'descricao': descricao,
      'imagem': imagem,
      'rating': rating,
      'tempo_preparacao': tempoPreparacao,
      'ingredientes': ingredientes,
      'modo_preparo': modoPreparo,
      'categoria': categoria,
      'is_favorito': isFavorito,
    };
  }

  @override
  List<Object?> get props => [
    id,
    titulo,
    descricao,
    imagem,
    rating,
    tempoPreparacao,
    ingredientes,
    modoPreparo,
    categoria,
    isFavorito,
  ];
}
