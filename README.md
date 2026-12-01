# Gerador de Cardápio da Padaria

Programa simples e leve para criar o cardápio de uma padaria e baixá-lo como imagem (PNG). Foi desenvolvido em Python como parte de uma ação extensionista na Panificadora Delícias & Sabores (Ribeirão das Neves, MG), pensado para ser usado até por quem não tem experiência com computador.

## Como usar (sem instalar nada)

1. Abra a aba **Releases**, no lado direito desta página.
2. Baixe o arquivo `Cardapio.zip` em *Assets*.
3. Extraia o zip em uma pasta comum (por exemplo, a Área de Trabalho).
4. Abra o `Cardapio.exe`. O programa abre no navegador.

**Observações**
- Mantenha a janela preta (console) aberta enquanto usa o programa. Fechá-la encerra o programa.
- O cardápio fica salvo na própria pasta do programa e continua lá quando você abrir de novo.
- O Windows pode mostrar um aviso na primeira vez. Clique em **Mais informações → Executar assim mesmo**.

## Como rodar pelo código (para desenvolvedores)

Requisitos: Python 3.10 ou superior.

```bash
pip install -r requirements.txt
streamlit run app.py
```

No Windows, também é possível dar dois cliques no `cardapio.bat`, que executa:

```bat
@echo off
cd /d "%~dp0"
python -m streamlit run app.py
```

## Como gerar o executável (Windows)

O executável é criado com o PyInstaller e precisa ser gerado no Windows.

**1. `launcher.py`** (na raiz do projeto):

```python
import os, sys
from streamlit.web import cli as stcli
import menu_render  # noqa: faz o PyInstaller incluir o Pillow e o módulo

base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))

if __name__ == "__main__":
    os.chdir(base)
    sys.argv = [
        "streamlit", "run", os.path.join(base, "app.py"),
        "--global.developmentMode=false",
        "--browser.gatherUsageStats=false",
        "--server.fileWatcherType=none",
    ]
    sys.exit(stcli.main())
```

**2. Ajuste no `app.py`**, para o cardápio ser salvo ao lado do `.exe` e não em uma pasta temporária:

```python
import sys
# ...
PASTA = Path(sys.executable).parent if getattr(sys, "frozen", False) else Path(__file__).parent
```

**3. Build**:

```bash
pip install -r requirements.txt
pip install pyinstaller
pyinstaller --noconfirm --clean --onedir --name Cardapio --collect-all streamlit --copy-metadata streamlit --add-data "app.py;." --add-data "menu_render.py;." launcher.py
```

O resultado fica em `dist/Cardapio/`. Compacte essa pasta em `Cardapio.zip` e anexe à release:

```powershell
Compress-Archive -Path dist\Cardapio -DestinationPath Cardapio.zip
```

Antes de compactar, apague `cardapio_salvo.json` e `cardapio_foto.jpg` de dentro de `dist/Cardapio`, se existirem, para não distribuir um cardápio de teste.

## Arquivos ignorados pelo Git

O `.gitignore` evita enviar arquivos pesados ou gerados:

```
build/
dist/
__pycache__/
cardapio_salvo.json
cardapio_foto.jpg
*.zip
```

## Estrutura do projeto

| Arquivo | Função |
|---|---|
| `app.py` | Interface do gerador (Streamlit) e salvamento do cardápio |
| `menu_render.py` | Desenho da imagem do cardápio (Pillow) |
| `launcher.py` | Ponto de entrada usado para gerar o executável |
| `cardapio.bat` | Atalho para abrir o programa pelo Python no Windows |
| `requirements.txt` | Dependências (Streamlit e Pillow) |
| `Cardapio.spec` | Configuração do build do PyInstaller |

## Tecnologias

Python, Streamlit, Pillow e PyInstaller.
