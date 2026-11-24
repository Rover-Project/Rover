from pathlib import Path
if __package__:  # python -m examples.<exemplo>.main, na raiz do repositório
    from .src.focus_app import ContinuousFocusApp
else:  # python main.py, dentro da pasta do exemplo
    from src.focus_app import ContinuousFocusApp

def main():
    config_path = Path(__file__).parent / "config.yaml"
    app = ContinuousFocusApp(config_path)

    try:
        app.run()
    except KeyboardInterrupt:
        print("\nExecução interrompida via terminal.")
    finally:
        app.cleanup()

if __name__ == "__main__":
    main()
