import cv2

# Cargar la imagen (cambia 'imagen.jpg' por tu imagen)
imagen = cv2.imread('Playboi.jpg')

# Redimensionar para que no sea muy grande (opcional)
imagen = cv2.resize(imagen, (600, 400))

# Convertir a escala de grises
gris = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)

# Aplicar desenfoque gaussiano
desenfoque = cv2.GaussianBlur(gris, (5, 5), 0)

# Aplicar detector de bordes Canny
bordes = cv2.Canny(desenfoque, 50, 150)

# Mostrar resultados
cv2.imshow('Original', imagen)
cv2.imshow('Bordes (Canny)', bordes)

# Esperar tecla para cerrar
cv2.waitKey(0)
cv2.destroyAllWindows()
