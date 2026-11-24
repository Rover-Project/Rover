from pathlib import Path
if __package__:  # python -m examples.<exemplo>.main, na raiz do repositório
    from .src.avoider import ObstacleAvoider
else:  # python main.py, dentro da pasta do exemplo
    from src.avoider import ObstacleAvoider

def main():
    config_path = Path(__file__).parent / "config.yaml"
    
    # Inicia o módulo passando o modo desejado ("only" ou "both")
    app = ObstacleAvoider(config_path, avoid_type="only")

    try:
        app.run()
    except KeyboardInterrupt:
        print("\nExecução interrompida via terminal.")
    finally:
        app.cleanup()

if __name__ == "__main__":
    main()
