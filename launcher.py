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