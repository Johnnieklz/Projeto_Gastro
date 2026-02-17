# Frontend - Projeto Gastronomia (Flutter)

Aplicação mobile de receitas com Flutter, utilizando Clean Architecture.

## 📁 Estrutura do Projeto

```
frontend/src/
├── config/              # Configurações (rotas, tema)
├── data/                # Camada de dados (API, BD local)
├── domain/              # Lógica de negócio pura
├── presentation/        # UI, widgets, state management
├── services/            # Serviços da aplicação
├── utils/               # Funções auxiliares
└── di/                  # Dependency Injection
```

## 🏗️ Arquitetura em Camadas

### Domain (Independente)

Contém as regras de negócio puras sem dependências externas:

- **entities**: Objetos de domínio
- **repositories**: Contratos (interfaces)
- **usecases**: Casos de uso

### Data (Implementação)

Implementa os repositórios e busca dados:

- **datasources**: Acesso a dados (remoto/local)
- **models**: DTOs com desserialização
- **repositories**: Implementação dos contratos

### Presentation (UI)

Interface com o usuário:

- **pages**: Telas da aplicação
- **widgets**: Componentes reutilizáveis
- **providers**: State Management (Provider)

## 🚀 Como Usar

1. **Instale as dependências:**

   ```bash
   flutter pub get
   ```

2. **Execute o app:**

   ```bash
   flutter run
   ```

3. **Gere modelos (se usar code generation):**
   ```bash
   flutter pub run build_runner build
   ```

## 📦 Dependências

- `provider`: State management
- `dio`: HTTP client
- `hive`: Local storage
- `supabase_flutter`: Backend
- `equatable`: Igualdade entre objetos

## 📝 Convenções

- Nomes de classes: PascalCase (`ReceitaModel`, `HomeProvider`)
- Nomes de arquivos: snake_case (`receita_model.dart`)
- Pastas por feature quando possível
- Separe apresentação da lógica de negócio

## 🔗 Integração com Backend

- Base URL: configurar em `utils/constants/app_constants.dart`
- Autenticação: via Supabase ou API
- Endpoints documentados em `services/api_service.dart`
