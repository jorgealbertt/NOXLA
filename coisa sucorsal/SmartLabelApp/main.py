import os
import sys
import webview


def resource_path(relative_path):
  """Obtiene la ruta absoluta segura para los recursos con PyInstaller"""
  try:
    base_path = sys._MEIPASS
  except Exception:
    base_path = os.path.abspath(".")
  return os.path.join(base_path, relative_path)


if __name__ == "__main__":
  # Obtenemos la ruta y reemplazamos las barras para que el navegador las lea perfecto
  html_path = resource_path("index.html")
  html_url = f"file:///{html_path.replace(os.sep, '/')}"

  window = webview.create_window(
      title=(
          "SmartLabel Studio Pro - Licenciado por Jorge Alberto Parejo"
          " Landinez"
      ),
      url=html_url,
      width=1280,
      height=800,
      resizable=True,
      min_size=(1024, 700),
  )

  webview.start()