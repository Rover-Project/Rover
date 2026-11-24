from pathlib import Path

if __package__:  # python -m examples.<exemplo>.main, na raiz do repositório
    from .src.tracker import CameraTracker
else:  # python main.py, dentro da pasta do exemplo
    from src.tracker import CameraTracker


def main():
    config_path = Path(__file__).parent / "config.yaml"
    tracker = CameraTracker(config_path)

    try:
        tracker.run()
    except KeyboardInterrupt:
        print("\nExecução interrompida via terminal.")
    finally:
        tracker.cleanup()


if __name__ == "__main__":
    main()
