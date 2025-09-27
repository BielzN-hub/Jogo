def main():
    print("=== Jogo da Palavra Chave ===\n")

    nome_jogador1 = input("Jogador 1, digite seu nome: ").strip()
    nome_jogador2 = input("Jogador 2, digite seu nome: ").strip()

    print(f"\n{nome_jogador1}, insira sua palavra-chave (será escondida do {nome_jogador2}):")
    palavra_chave = input().strip()

    print("\n" * 50)

    print(f"{nome_jogador2}, agora é sua vez de tentar adivinhar a palavra-chave!\n")

    tentativas = 0
 
    while True:
        tentativa = input("Digite sua tentativa: ").strip()
        tentativas += 1

        if tentativa.lower() == palavra_chave.lower():
            print(f"\nParabéns, {nome_jogador2}! Você acertou a palavra-chave '{palavra_chave}' em {tentativas} tentativas.")
            break
        else:
            print("Errado! Tente novamente.\n")

if __name__ == "__main__":
    main()