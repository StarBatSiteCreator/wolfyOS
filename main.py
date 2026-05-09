system = {
"name": "Wolfy",
"seunome": input("Digite seu nome porque eu sou curioso\n>>> "),
"version": "1.0 NB (Not Beta)"
}
syste = "wolfyOS"
import sys
import time
import os
import random
from datetime import datetime
def instalar():
    etapas = [
        "kernel.sys",
        "bootloader.bin",
        "ui.dll",
        "apps.zip"
    ]

    print(f"[{syste.upper()} SYSTEM] Iniciando instalação...\n")

    for i, arquivo in enumerate(etapas, start=1):
        for p in range(25):  # progresso por etapa

            progresso = (i - 1) * 25 + p

            sys.stdout.write(
                f"\r[{progresso:3}%] Instalando {arquivo}..."
            )
            sys.stdout.flush()

            time.sleep(0.03)

    print("\n\nSistema instalado com sucesso!\n")
instalar()
def ideias():
	import os
	import random
	appideias = {
	"name": input("Qual é o nome do mascote? "),
	"seunome": input("Escolha um nome ")
	}
	os.system("cls" if os.name == "nt" else "clear")
	ideias = [
	"Um jogo de um viajante no espaço com história",
	"Um jogo com estética cute",
	"Uma plataforma de jogos inspirada no Friv",
	"Um jogo estilo anos oitenta",
	"Um input game usando apenas python com random, rich, input, print, if/else/elif e variáveis"
	]
	ideia = random.choice(ideias)
	print(f'Olá {appideias["seunome"]}! eu sou o {appideias["name"]}\n\n')
	print(f"A ideia do momento é: \n\n{ideia}")
print(f"[{syste.upper()} SYSTEM]")
infos = [
    "O sistema gosta de jogos retrô.",
    "Esse sistema nasceu de um gerador de ideias.",
    "Wolfy acha Python legal.",
]
os.system("cls" if os.name == "nt" else "clear")
hora = datetime.now().strftime("%H:%M")
print(f"[{syste.upper()} SYSTEM]")
print(f'Olá {system["seunome"]}! eu sou o {system["name"]}\n\n')
print(f"A hora é: \n\n{hora}")
while True:
	pri = input(f"""
	[{syste.upper()} SYSTEM]
	Digite o número para abrir:
	1. – Abrir app de ideias
	2. – Sobre o sistema
	3. – Nome do mascote
	4. – Sair
	5. –  Informações Interessantes
	""").strip()
	if pri == "3":
		print(system["name"])
	elif pri == "1":
		ideias()
	elif pri == "2":
		print(f'''Nome do sistema: {syste} {system["version"]}
		Versão do sistema: {system["version"]}''')
	elif pri == "5":
		print(f"[{syste.upper()} SYSTEM]")
		print("Informações interessantes:\n\n")
		print(random.choice(infos))
	elif pri == "4":
		print(f"[SAINDO DO {syste.upper()} SYSTEM]...")
		time.sleep(2)
	
		print("Fechando aplicativos...")
		time.sleep(2)
			
		print("Salvando sessão...")
		time.sleep(2)
			
		print("Sistema desligado.")
		time.sleep(2)	
		os.system("cls" if os.name == "nt" else "clear")
		print("")
		break
else:
	print("Número Inválido!")