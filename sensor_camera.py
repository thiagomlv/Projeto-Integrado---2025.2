
import cv2
import time
from datetime import datetime
from gpiozero import DistanceSensor
from gpiozero.pins.lgpio import LGPIOFactory
from signal import pause

# ---------------------------
# Configuração do GPIO e sensor
# ---------------------------
factory = LGPIOFactory()

# TRIG e ECHO do HC-SR04
TRIG_PIN = 23
ECHO_PIN = 24

# Distância máxima medida pelo sensor (em metros)
MAX_DISTANCE = 2.0

# Distância limite para disparar a câmera (em metros)
THRESHOLD_DISTANCE = 0.3  # 30 cm

sensor = DistanceSensor(
    echo=ECHO_PIN,
    trigger=TRIG_PIN,
    max_distance=MAX_DISTANCE,
    threshold_distance=THRESHOLD_DISTANCE,
    pin_factory=factory
)

# ---------------------------
# Inicializa a câmera
# ---------------------------
camera = cv2.VideoCapture(0, cv2.CAP_V4L2)

if not camera.isOpened():
    print("[ERRO] Câmera não encontrada")
    exit(1)

# Descarta alguns frames iniciais
for _ in range(5):
    camera.read()

# ---------------------------
# Função para capturar a foto
# ---------------------------
def tirar_foto():
    # Faz leituras consecutivas para evitar falsos disparos
    valid_count = 0
    for _ in range(5):  # 5 leituras rápidas
        if sensor.distance <= THRESHOLD_DISTANCE:
            valid_count += 1
        time.sleep(0.05)  # 50 ms entre leituras

    # Só dispara se pelo menos 3 leituras confirmarem
    if valid_count >= 3:
        ret, frame = camera.read()
        if ret:
            filename = datetime.now().strftime("foto_%Y%m%d_%H%M%S.jpg")
            cv2.imwrite(filename, frame)
            print(f"[INFO] Foto tirada: {filename}")
        else:
            print("[ERRO] Não foi possível capturar imagem")
    else:
        print("[INFO] Falso disparo detectado, ignorado.")

# ---------------------------
# Loop principal para mostrar distância em tempo real
# ---------------------------
try:
    print("[INFO] Sistema iniciado. Aproxime um objeto a menos de 30 cm para disparar.")
    while True:
        distancia = sensor.distance  # em metros
        print(f"[SENSOR] Distância: {distancia:.2f} m")
        time.sleep(0.5)  # atualiza a cada meio segundo
        # dispara manualmente a função caso esteja em range
        if distancia <= THRESHOLD_DISTANCE:
            tirar_foto()

except KeyboardInterrupt:
    print("\n[INFO] Encerrando programa...")
    camera.release()
    cv2.destroyAllWindows()


