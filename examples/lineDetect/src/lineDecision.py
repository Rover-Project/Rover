from roverlib.modules.movement.PID import PID
from roverlib.modules.movement.robot import Robot 
from roverlib.modules.movement.motorCalibration import Calibration 
from roverlib.utils.config_manager import Config


class decision:
    def __init__(self, config: Config):
        self.search_speed = 60 # Velocidade padrao de busca
        self.motor_config = config.get("gpio")["motor"] # Configuracao dos motores (config.yaml do exemplo)
        self.x_speed = 40 # Velocidade base para seguir a pista ou a linha
        self.height = 640
        self.width = 640
        self.history = [] # memoria para corrigir um desvio de percurso
        self.max_history = 30 # Limite de deteccoes na memoria
        self.x_center = self.width / 2 # Centro da cam
        self.right_s = self.x_speed # Velocidade padrao para motor direito
        self.left_s = self.x_speed # Velocidade padrao para motor esquerdo

        self.robot = Robot(
            left=self.motor_config["left"], 
            right=self.motor_config["right"],
            calibration=Calibration(
                right=self.motor_config["calibration"]["right"],
                left=self.motor_config["calibration"]["left"]
            )
        )
        
        # Só o termo proporcional é usado (controller_P), por isso ki e kd ficam em zero
        self.pid_x = PID(
            kp=(self.x_speed / self.x_center),
            ki=0,
            kd=0
        )

    def decide(self, frame, lr_lines: tuple, target_line, drive_mode: str):
        # Se nao houver um modo selecionado, o Rover fica parado
        if not drive_mode:
            self.robot.stop()
            return "Selecione um modo", 0
        
        # Define o centro da camera para o calculo do erro
        center_cam = frame.shape[1] / 2

        # Duas linhas paralelas (Estrada)
        if drive_mode == "road":
            # Se pelo menos uma das linhas (esquerda ou direita) foi encontrada:
            if lr_lines and (lr_lines[0] or lr_lines[1]):
                left_line = lr_lines[0]
                right_line = lr_lines[1]

                if len(self.history) > self.max_history:
                    self.history.pop(0)

                self.history.append((left_line, right_line))
            
            # Se for none, define left e right como none
            else: 
                left_line = None
                right_line = None

                if not self.history:
                    self.robot.turn_right(self.search_speed)
                    return "perdido", 0

                else:
                    self.robot.backward(self.x_speed, duration=2)
                    return "voltando", 0
            
            # Se tem as duas linhas, centro da pista = (x1 + x2) / 2
            if left_line and right_line:
                center_road = (left_line[1][0] + right_line[1][0]) / 2
                
            elif left_line and not right_line:
                center_road = left_line[1][0] + 100

            else:
                center_road = right_line[1][0] - 100

            # calculo do erro
            erro = center_cam - center_road
            # Ajuste de velocidad
            adjustment = self.pid_x.controller_P(erro)
            # Atribuicao dos Velocidade dos motores esquerdo e direito 
            self.left_s = (self.x_speed - adjustment)
            self.right_s = (self.x_speed + adjustment)

        # Linha unica (Competicao)
        elif drive_mode == "line": 
            # Se a linha alvo for detectada
            if target_line:

                if len(self.history) > self.max_history:
                    self.history.pop(0)

                self.history.append(target_line)

                # center_line = posicao x da linha
                center_line = target_line[1][0]
                erro = center_cam - center_line

                adjustment = self.pid_x.controller_P(erro)

                # Mesma convencao do modo road: linha a direita (erro < 0) acelera a roda esquerda
                self.left_s = (self.x_speed - adjustment)
                self.right_s = (self.x_speed + adjustment)

            else: 
                if not self.history:
                    self.robot.turn_right(self.search_speed)
                    return "perdido", 0

                else:
                    self.robot.backward(self.x_speed, duration=2)
                    return "Voltando", 0

        self.robot.move(speed_left=self.left_s, speed_right=self.right_s)
        direcao = "Frente" if erro < 10 and erro > -10 else ("Direita" if erro < 0 else "Esquerda")

        return direcao, erro

    def cleanup(self):
        # Para os motores e libera os pinos
        self.robot.cleanup()