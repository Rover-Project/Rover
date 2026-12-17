class ObjectDecision:
    """
    Decide como o Rover se move a partir do objeto detectado.

    O erro é a distância horizontal, em pixels, entre o centro do objeto e o centro da
    imagem: positivo com o objeto à direita. As velocidades seguem a mesma convenção dos
    outros exemplos: para virar à direita, a roda esquerda gira mais rápido.

    - Objeto a perseguir: anda para a frente virando na direção dele (controle proporcional).
    - Objeto a evitar no caminho (perto do centro): gira para o lado oposto.
    - Objeto a evitar fora do caminho: segue em frente devagar.
    - Nenhum objeto: para.
    """

    def __init__(self, center_cam: float, base_speed: float = 35, margin: float = 80):
        """
        Args:
            center_cam (float): coordenada x do centro da imagem, em pixels.
            base_speed (float): velocidade para a frente, de 0 a 100. Padrão 35.
            margin (float): distância ao centro, em pixels, abaixo da qual um objeto a
                evitar é considerado "no caminho". Padrão 80.
        """
        self.center_cam = center_cam
        self.base_speed = base_speed
        self.margin = margin
        self.kp = base_speed / center_cam  # erro máximo (borda da imagem) = base_speed

    def decision(self, coords, avoid_object: bool):
        """
        Args:
            coords (list | None): caixa do objeto `[x1, y1, x2, y2]`, ou None se não houver objeto.
            avoid_object (bool): True para um objeto a evitar, False para um objeto a perseguir.

        Returns:
            tuple: `(situacao, erro, velocidade_esquerda, velocidade_direita)`, com as
                velocidades de -100 a 100, prontas para `Robot.move()`.
        """
        if not coords:
            return "Nada a fazer", 0.0, 0.0, 0.0

        x_center = (coords[0] + coords[2]) / 2
        erro = x_center - self.center_cam

        if avoid_object:
            if abs(erro) < self.margin:
                # Objeto no caminho: gira para o lado oposto ao do objeto
                speed = self.base_speed
                if erro >= 0:
                    return "Desviando para a esquerda", erro, -speed, speed
                return "Desviando para a direita", erro, speed, -speed
            # Objeto fora do caminho: segue devagar
            slow = self.base_speed / 2
            return "Objeto fora do caminho", erro, slow, slow

        # Objeto a perseguir: avança corrigindo a direção
        adjustment = self.kp * erro
        return "Perseguindo", erro, self.base_speed + adjustment, self.base_speed - adjustment
