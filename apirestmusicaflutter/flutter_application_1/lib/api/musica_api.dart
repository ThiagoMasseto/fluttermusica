import 'package:get/get.dart';
import '../model/musica.dart';

class MusicaApi extends GetConnect {
  @override
  void onInit() {
    // Altere para o IP da sua máquina se estiver testando em emulador Android (ex: 10.0.2.2:8000)
    httpClient.baseUrl = 'http://127.0.0.1:8000';
    super.onInit();
  }

  Future<Response<List<Musica>>> listar() {
    return get(
      '/musicas',
      decoder: (data) {
        if (data is List) {
          return data.map((e) => Musica.fromJson(e)).toList();
        }
        return <Musica>[];
      },
    );
  }

  Future<Response<Musica>> buscar(int id) {
    return get(
      '/musicas/$id',
      decoder: (data) {
        return Musica.fromJson(data);
      },
    );
  }

  Future<Response<Musica>> cadastrar(Musica musica) {
    return post(
      '/musicas',
      musica.toJson(),
      decoder: (data) {
        return Musica.fromJson(data);
      },
    );
  }

  Future<Response<Musica>> atualizar(int id, Musica musica) {
    return put(
      '/musicas/$id',
      musica.toJson(),
      decoder: (data) {
        return Musica.fromJson(data);
      },
    );
  }

  Future<Response> excluir(int id) {
    return delete('/musicas/$id');
  }
}
