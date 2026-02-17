class ReceitaEntity {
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

  ReceitaEntity({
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
}
