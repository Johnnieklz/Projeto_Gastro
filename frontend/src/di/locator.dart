// Esta é a configuração do GetIt para Dependency Injection
// Você pode usar este padrão para injetar dependências em toda sua aplicação

class ServiceLocator {
  static void setupLocator() {
    // Serviços
    // GetIt().registerSingleton<ApiService>(ApiService());

    // Data Sources
    // GetIt().registerSingleton<ReceitasRemoteDataSource>(
    //   ReceitasRemoteDataSourceImpl(GetIt().get<ApiService>()),
    // );

    // Repositories
    // GetIt().registerSingleton<ReceitaRepository>(
    //   ReceitaRepositoryImpl(GetIt().get<ReceitasRemoteDataSource>()),
    // );

    // Use Cases
    // GetIt().registerSingleton<ObterReceitasUseCase>(
    //   ObterReceitasUseCase(GetIt().get<ReceitaRepository>()),
    // );

    // Providers
    // GetIt().registerSingleton<ReceitasProvider>(
    //   ReceitasProvider(GetIt().get<ObterReceitasUseCase>()),
    // );
  }
}
