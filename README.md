# Flutter Música API REST

[🇧🇷 Português](#-português) | [🇺🇸 English](#-english)

---

## 🇧🇷 Português

Aplicação Flutter integrada a uma API REST de músicas, estruturada com o pacote **GetX (`GetConnect`)** para consumo de endpoints CRUD (`/musicas`).

### ✨ Funcionalidades e Estrutura
- **Modelo (`lib/model/musica.dart`):** Classe `Musica` (`id`, `titulo`, `artista`, `album`, `ano`) com serialização `fromJson` e `toJson`.
- **Cliente API (`lib/api/musica_api.dart`):** Classe `MusicaApi` estendendo `GetConnect` com métodos para:
  - `listar()` (`GET /musicas`)
  - `buscar(id)` (`GET /musicas/$id`)
  - `cadastrar(musica)` (`POST /musicas`)
  - `atualizar(id, musica)` (`PUT /musicas/$id`)
  - `excluir(id)` (`DELETE /musicas/$id`)
- **Entrada (`lib/main.dart`):** Estrutura inicial do app Flutter (`MeuApp`).

### 🛠️ Tecnologias
- Flutter & Dart (SDK `^3.12.2`)
- `get` (`^4.6.6`)
- `device_preview` (`^1.3.1`)

### 🚀 Como executar
1. Acesse a pasta do projeto Flutter:
   ```bash
   cd apirestmusicaflutter/flutter_application_1
   ```
2. Instale as dependências e execute:
   ```bash
   flutter pub get
   flutter run
   ```
   *(Para testar com uma API local no emulador Android, ajuste `baseUrl` em `lib/api/musica_api.dart` para `http://10.0.2.2:8000`.)*

---

## 🇺🇸 English

Flutter application integrated with a music REST API, structured with **GetX (`GetConnect`)** to consume CRUD endpoints (`/musicas`).

### ✨ Features & Structure
- **Model (`lib/model/musica.dart`):** `Musica` class (`id`, `titulo`, `artista`, `album`, `ano`) with `fromJson` and `toJson` serialization.
- **API Client (`lib/api/musica_api.dart`):** `MusicaApi` class extending `GetConnect` with methods to:
  - `listar()` (`GET /musicas`)
  - `buscar(id)` (`GET /musicas/$id`)
  - `cadastrar(musica)` (`POST /musicas`)
  - `atualizar(id, musica)` (`PUT /musicas/$id`)
  - `excluir(id)` (`DELETE /musicas/$id`)
- **Entrypoint (`lib/main.dart`):** Initial Flutter app scaffold (`MeuApp`).

### 🛠️ Technologies
- Flutter & Dart (SDK `^3.12.2`)
- `get` (`^4.6.6`)
- `device_preview` (`^1.3.1`)

### 🚀 How to run
1. Navigate to the Flutter project directory:
   ```bash
   cd apirestmusicaflutter/flutter_application_1
   ```
2. Install dependencies and run:
   ```bash
   flutter pub get
   flutter run
   ```
   *(If testing against a local API on an Android emulator, update `baseUrl` in `lib/api/musica_api.dart` to `http://10.0.2.2:8000`.)*
