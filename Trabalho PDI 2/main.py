import cv2 as cv
import numpy as np
import os


def filtragem_high_boost(m, k, imagem):

    imagemcinza = cv.cvtColor(imagem, cv.COLOR_BGR2GRAY)
    imagemcinza_mascara = cv.blur(imagemcinza, (m, m))
    nitidez = imagemcinza.astype(np.int16) - imagemcinza_mascara.astype(np.int16)

    if (k <= 2):
        high_boost =  (k - 1) * imagemcinza + nitidez
    else:
        high_boost = imagemcinza + nitidez / (k - 1)

    high_boost = np.where(high_boost > 255, 255, high_boost)
    high_boost = np.where(high_boost < 0, 0, high_boost)

    imagem_nova= cv.cvtColor(high_boost.astype(np.uint8), cv.COLOR_GRAY2BGR)

    return imagem_nova



def main():

    # Valores de m e k utilizadas nas instâncias de teste
    mascaras = [1, 3, 5, 7, 9]
    peso_funcao_high_boost = [1, 1.5, 2, 3, 4]

    imagem1 = cv.imread('./Imagens/imagem1.jpg')
    imagem2 = cv.imread('./Imagens/imagem2.jpg')
   

    if not os.path.isdir("Resultados"):
        os.makedirs("Resultados")
        os.makedirs("Resultados/Imagem1")
        os.makedirs("Resultados/Imagem2")
        

    for m in mascaras:
        for k in peso_funcao_high_boost:

            imagem_nova1 = filtragem_high_boost(m, k, imagem1)
            imagem_nova2 = filtragem_high_boost(m, k, imagem2)
            cv.imwrite(f'Resultados/Imagem1/imagem_{m}_{k}.jpg', imagem_nova1)
            cv.imwrite(f'Resultados/Imagem2/imagem_{m}_{k}.jpg', imagem_nova2)
            
    print("Agora é com você. Digite um valor inteiro positivo para m(tamanho da máscara) e \num número flutuante positivo a partir de 1 para k(magnitude do high boost) para gerar uma nova imagem: ")
    print("Se não quiser processar uma nova imagem digite -1 em m:")
    m = int(input("m: "))        
    k = int(input("k: "))
    if (m != -1):

        imagem_nova1 = filtragem_high_boost(m, k, imagem1)
        imagem_nova2 = filtragem_high_boost(m, k, imagem2)
        cv.imwrite(f'Resultados/Imagem1/imagem_{m}_{k}.jpg', imagem_nova1)
        cv.imwrite(f'Resultados/Imagem2/imagem_{m}_{k}.jpg', imagem_nova2)
        

if __name__ == "__main__":
    main()
