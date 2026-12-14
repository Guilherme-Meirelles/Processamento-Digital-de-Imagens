import cv2 as cv
import numpy as np
import os


def modificar_matiz_da_imagem(imagem, H, d):

    imagem_hsv = cv.cvtColor(imagem,cv.COLOR_BGR2HSV)
    h_imagem, s, v = cv.split(imagem_hsv)
    h_imagem_2 = h_imagem.astype(np.int16) * 2
    
    if(H == -1):
        h_imagem_nova = h_imagem_2

    elif (H + d >= 360):

        hd_fora_do_intervalo = (H + d) - 360
        h_imagem_nova = np.where((h_imagem_2 >= H - d) | (h_imagem_2 <= hd_fora_do_intervalo), h_imagem_2 - 180, h_imagem_2)

    elif (H - d < 0):
        
        hd_fora_do_intervalo = (H - d) + 360
        h_imagem_nova = np.where((h_imagem_2 <= H+d) | (h_imagem_2 >= hd_fora_do_intervalo), h_imagem_2 - 180, h_imagem_2)

    else:
        h_imagem_nova = np.where((h_imagem_2 <= H+d) & (h_imagem_2 >= H - d), h_imagem_2 - 180, h_imagem_2)


    h_imagem_nova = np.where(h_imagem_nova < 0, h_imagem_nova + 360, h_imagem_nova)

    h_imagem_nova = h_imagem_nova / 2
    h_imagem_nova = h_imagem_nova.astype(np.uint8)
    imagem_nova_hsv = cv.merge([h_imagem_nova, s, v])
    imagem_nova_rgb = cv.cvtColor(imagem_nova_hsv, cv.COLOR_HSV2BGR)

    return imagem_nova_rgb



    

def main():
    
    #Instâncias de testes (H, d)
    faixa_de_valores_de_testes = [(180,180), (90,180), (270,180),  (0, 180), (180, 90), (60, 90) , (240, 90), (0, 90), (0,0), (225, 0), (100, 0), (120, 150), (300, 150), (200, 150), (180,40) , (330, 40), (40, 40), (288, 55), (77, 97), (159, 114)]
    imagem1 = cv.imread('./Imagens/imagem1.png')
    imagem2 = cv.imread('./Imagens/imagem2.png')
    imagem3 = cv.imread('./Imagens/imagem3.png')

    if not os.path.exists("Resultados"):
        os.makedirs("Resultados")
        os.makedirs("Resultados/Imagem1")
        os.makedirs("Resultados/Imagem2")
        os.makedirs("Resultados/Imagem3")

    for c,d in enumerate(faixa_de_valores_de_testes):
        imagem1_nova = modificar_matiz_da_imagem(imagem1, d[0], d[1])
        imagem2_nova = modificar_matiz_da_imagem(imagem2, d[0], d[1])
        imagem3_nova = modificar_matiz_da_imagem(imagem3, d[0], d[1])

        #O número da imagem resultante é equivalente a posicão da instância de teste na variável faixa_de_valores_de_testes
        cv.imwrite(f'./Resultados/Imagem1/Resultado{c+1}.png', imagem1_nova)
        cv.imwrite(f'./Resultados/Imagem2/Resultado{c+1}.png', imagem2_nova)
        cv.imwrite(f'./Resultados/Imagem3/Resultado{c+1}.png', imagem3_nova)

    print("Agora é com você. Digite um valor H(0 a 360) e d(0 a 180) para gerar uma nova imagem: ")
    print("Se não quiser processar uma nova imagem digite -1 em H:")
    H = int(input("H: "))        
    d = int(input("d: "))
    imagem1_nova = modificar_matiz_da_imagem(imagem1, H, d)
    imagem2_nova = modificar_matiz_da_imagem(imagem2, H, d)
    imagem3_nova = modificar_matiz_da_imagem(imagem3, H, d)

    cv.imwrite(f'./Resultados/Imagem1/Resultado_usuario.png', imagem1_nova)
    cv.imwrite(f'./Resultados/Imagem2/Resultado_usuario.png', imagem2_nova)
    cv.imwrite(f'./Resultados/Imagem3/Resultado_usuario.png', imagem3_nova)


if __name__ == "__main__":
    main()

