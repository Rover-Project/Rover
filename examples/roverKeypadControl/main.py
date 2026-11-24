from pathlib import Path
if __package__:  # python -m examples.<exemplo>.main, na raiz do repositório
    from .src.keypad_controller import KeypadController
else:  # python main.py, dentro da pasta do exemplo
    from src.keypad_controller import KeypadController

def main():
    config_path = Path(__file__).parent / "config.yaml"
    controller = KeypadController(config_path)

    try:
        controller.run()
    except KeyboardInterrupt:
        print("\nExecução interrompida via terminal.")
    finally:
        # Garante que os pinos GPIO e a câmera sejam liberados
        controller.cleanup()

if __name__ == "__main__":
    main()