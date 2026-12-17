import cv2
from pathlib import Path
from ultralytics import YOLO
from roverlib.modules.movement.robot import Robot
from roverlib.modules.movement.motorCalibration import Calibration
from roverlib.plugins.camera.camera import Camera
from roverlib.utils.config_manager import Config
from .decision import ObjectDecision

class YoloDetectorApp:
    def __init__(self, config_path: Path):
        self.config = Config(config_path)
        camera_configs = self.config.get("camera")

        self.height = 640
        self.width = 640
        self.center_cam = self.width / 2

        self.picam = Camera(self.height, self.width)
        self.picam.start()

        self.picam.set_saturation(camera_configs.get("saturation", 1))
        self.picam.set_brightness(camera_configs.get("brigh", 0.25))
        self.picam.set_contrast(camera_configs.get("contrast", 1))

        # Motores, com os pinos e a calibração do config.yaml
        motor_config = self.config.get("gpio")["motor"]
        calibration = motor_config.get("calibration", {}) or {}
        self.robot = Robot(
            left=motor_config["left"],
            right=motor_config["right"],
            calibration=Calibration(
                right=calibration.get("right", 1),
                left=calibration.get("left", 1),
            ),
        )
        self.moving = False  # começa pausado: 'c' inicia, 'p' pausa

        # Carrega o modelo a partir da raiz do exemplo
        model_path = config_path.parent / "yolov8n.pt"
        self.model = YOLO(str(model_path))

        self.od = ObjectDecision(self.center_cam)
        self.target_objects = [0, 13, 24, 26, 39, 41, 56, 63, 64, 66, 67, 73]
        self.avoid_objects = [0, 13, 24, 26, 56, 63, 66, 67]
        self.persue_objects = [39, 41, 64, 73]

    @staticmethod
    def _largest_box(boxes):
        """Escolhe o objeto de maior área (o mais próximo da câmera), ou None."""
        best, best_area = None, 0
        for box in boxes:
            x1, y1, x2, y2 = box.xyxy[0].tolist()
            area = (x2 - x1) * (y2 - y1)
            if area > best_area:
                best, best_area = ([x1, y1, x2, y2], int(box.cls[0])), area
        return best

    def run(self):
        print("Iniciando detecção com YOLOv8. 'c' inicia o movimento, 'p' pausa e 'q' sai.")
        while True:
            frame = self.picam.get_frame()
            if frame is None:
                continue

            results = self.model.predict(frame, conf=0.5, classes=self.target_objects, verbose=False)

            try:
                result = results[0]
                noted_frame = result.plot()

                inference_time = result.speed['inference']
                fps = 1000 / inference_time if inference_time > 0 else 0
                text = f'FPS: {fps:.1f}'

                font = cv2.FONT_HERSHEY_COMPLEX
                text_size = cv2.getTextSize(text, font, 1, 2)[0]
                text_x = noted_frame.shape[1] - text_size[0] - 10
                text_y = text_size[1] + 10
                cv2.putText(noted_frame, text, (text_x, text_y), font, 1, (0, 255, 0), 2, cv2.LINE_AA)

                # Decide pelo objeto mais próximo (maior caixa)
                target = self._largest_box(result.boxes)
                if target is None:
                    situation, erro, left, right = self.od.decision(None, False)
                else:
                    coords, class_id = target
                    situation, erro, left, right = self.od.decision(coords, class_id in self.avoid_objects)

                if self.moving:
                    self.robot.move(speed_left=left, speed_right=right)
                else:
                    self.robot.stop()
                    situation = f"Pausado ({situation})"

                cv2.putText(noted_frame, situation, (10, text_y + 60), font, 0.8, (255, 0, 0), 2, cv2.LINE_AA)
                cv2.putText(noted_frame, f"erro: {erro:.0f}", (10, text_y + 100), font, 0.8, (0, 0, 255), 2, cv2.LINE_AA)
                cv2.imshow("detection", noted_frame)

                key = cv2.waitKey(1) & 0xFF
                if key == ord("c"):
                    self.moving = True
                elif key == ord("p"):
                    self.moving = False
                elif key == ord("q"):
                    break

            except Exception as e:
                self.robot.stop()
                print(f"Error: {e}")

    def cleanup(self):
        print("\nEncerrando câmera, motores e modelo...")
        self.robot.cleanup()
        if self.picam:
            self.picam.cleanup()
        cv2.destroyAllWindows()
