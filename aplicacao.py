# aplicacao.py
from listanaoordenada import ListaNaoOrdenada, No


class Musica:
    def __init__(self, titulo, artista):
        self.titulo = titulo.strip()
        self.artista = artista.strip()

    # Comparação sem diferenciar maiúsculas/minúsculas (usada pelo Buscar)
    def __eq__(self, outra):
        return (isinstance(outra, Musica)
                and self.titulo.lower() == outra.titulo.lower()
                and self.artista.lower() == outra.artista.lower())

    # Como a música aparece no Imprimir
    def __str__(self):
        return f"{self.titulo} - {self.artista}"


def inserir_no_final(playlist, musica):
    """Insere no fim usando apenas os métodos do No (sem alterar a lista)."""
    novo = No(musica)
    if playlist.inicio is None:
        playlist.inicio = novo
        return
    atual = playlist.inicio
    while atual.pegaProximo() is not None:
        atual = atual.pegaProximo()
    atual.botaProximo(novo)


def ler_musica():
    titulo = input("Título: ").strip()
    artista = input("Artista: ").strip()
    if not titulo or not artista:
        print("Título e artista não podem ficar vazios.")
        return None
    return Musica(titulo, artista)


def menu():
    print("\n=== GERENCIADOR DE PLAYLIST ===")
    print("1 - Adicionar música no início")
    print("2 - Adicionar música no final")
    print("3 - Listar músicas")
    print("4 - Buscar música")
    print("5 - Contar músicas")
    print("0 - Sair")


def main():
    playlist = ListaNaoOrdenada()

    while True:
        menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            musica = ler_musica()
            if musica:
                playlist.Inserir(musica)
                print(f"'{musica}' adicionada no início.")

        elif opcao == "2":
            musica = ler_musica()
            if musica:
                inserir_no_final(playlist, musica)
                print(f"'{musica}' adicionada no final.")

        elif opcao == "3":
            if playlist.Tamanho() == 0:
                print("A playlist está vazia.")
            else:
                print("\n--- Playlist atual ---")
                playlist.Imprimir()

        elif opcao == "4":
            if playlist.Tamanho() == 0:
                print("A playlist está vazia.")
            else:
                musica = ler_musica()
                if musica:
                    if playlist.Buscar(musica):
                        print(f"'{musica}' está na playlist.")
                    else:
                        print(f"'{musica}' NÃO foi encontrada.")

        elif opcao == "5":
            print(f"Total de músicas: {playlist.Tamanho()}")

        elif opcao == "0":
            print("Encerrando o programa. Até logo!")
            break

        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()