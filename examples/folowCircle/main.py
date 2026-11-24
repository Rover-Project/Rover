from pathlib import Path
if __package__:  # python -m examples.<exemplo>.main, na raiz do repositório
    from .src.follower import CircleFollower
else:  # python main.py, dentro da pasta do exemplo
    from src.follower import CircleFollower

def main():
    config_path = Path(__file__).parent / "config.yaml"
    app = CircleFollower(config_path)

    try:
        app.run()
    except KeyboardInterrupt:
        print("\nExecução interrompida via terminal.")
    finally:
        app.cleanup()

if __name__ == "__main__":
    main()