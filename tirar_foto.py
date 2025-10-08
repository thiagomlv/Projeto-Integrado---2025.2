import cv2
from datetime import datetime
import time

camera = cv2.VideoCapture(0) # inicializa a camera

# verificacaoo se a camera abriu corretamente
if not camera.isOpened():
    print("[ERRO] Câmera não encontrada")
    exit(1)

# descarta alguns frames iniciais (opencv pode tirar fotos pouco nitídas inicialmente)
for _ in range(5):
    camera.read()


# funcao para capturar a foto e salvar em disco
def tirar_foto():
    ret, frame = camera.read()
    if ret:
        filename = datetime.now().strftime("foto_%Y%m%d_%H%M%S.jpg")
        cv2.imwrite(filename, frame)
        print(f"[INFO] Foto tirada: {filename}")
    else:
        print("[ERRO] Não foi possível capturar imagem")

# tira 5 fotos espaçadas de um tempo constante
for i in range(4):

    time.sleep(1) 
    tirar_foto()

# finaliza
camera.release()
cv2.destroyAllWindows()
