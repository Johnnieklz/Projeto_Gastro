class UsuarioEntity {
  final String id;
  final String nome;
  final String email;
  final String? fotoPerfil;
  final String? bio;
  final DateTime dataCriacao;

  UsuarioEntity({
    required this.id,
    required this.nome,
    required this.email,
    this.fotoPerfil,
    this.bio,
    required this.dataCriacao,
  });
}
