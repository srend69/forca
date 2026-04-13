import random, os

TEMAS = {
    "1": ("animais.txt", ["GATO", "CACHORRO", "LEAO", "GIRAFA", "ZEBRA"]),
    "2": ("carros.txt", ["FUSCA", "TESLA", "FERRARI", "HONDA", "FORD"]),
    "3": ("jogos.txt", ["XADREZ", "TETRIS", "MARIO", "ZELDA", "GTA"])
}

def configurar_arquivos():
    for arq, lista in TEMAS.values():
        if not os.path.exists(arq):
            with open(arq, "w", encoding="utf-8") as f: f.write("\n".join(lista))

def jogar_forca():
    op = input("\n1-Animais | 2-Carros | 3-Jogos: ")
    if op not in TEMAS: return print("Inválido!")

    with open(TEMAS[op][0], "r", encoding="utf-8") as f:
        palavra = random.choice(f.read().splitlines()).upper()

    exibicao, tentadas, erros = ["_"] * len(palavra), set(), 0

    while erros < 6 and "_" in exibicao:
        print(f"\n{' '.join(exibicao)} | Erros: {erros}/6")
        letra = input("Letra: ").upper().strip()

        if not letra.isalpha() or len(letra) != 1 or letra in tentadas: continue
        
        tentadas.add(letra)
        if letra in palavra:
            exibicao = [letra if palavra[i] == letra else exibicao[i] for i in range(len(palavra))]
        else:
            erros += 1; print("❌ Errou!")

    print(f"🎉 Ganhou!" if "_" not in exibicao else f"💀 Perdeu! Era: {palavra}")

def adivinhacao():
    secreto, tent = random.randint(1, 100), 0
    while True:
        try:
            chute = int(input("\nChute (1-100): ")); tent += 1
            if chute == secreto: return print(f"🎉 Acertou em {tent}!")
            print("Maior ↑" if chute < secreto else "Menor ↓")
        except: print("Apenas números!")

if __name__ == "__main__":
    configurar_arquivos()
    menu = {"1": adivinhacao, "2": jogar_forca}
    while True:
        esc = input("\n1-Adivinhação | 2-Forca | 3-Sair: ")
        if esc == "3": break
        menu.get(esc, lambda: print("Opção inválida!"))()