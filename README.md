# Unisolvedor 346 de sopas de letras

Programa que resuelve sopas de letras a partir de una imagen. Cargas la foto o captura de la sopa, escribes la lista de palabras que debe encontrar y el programa marca sobre la imagen cada lugar donde aparecen.

## Estado

En desarrollo. Todavía no hay una versión utilizable.

## Funcionamiento previsto

1. Cargas una imagen de la sopa de letras.
2. Escribes la lista de palabras a buscar.
3. El programa identifica la cuadrícula y busca cada palabra en las ocho direcciones: horizontal, vertical, diagonal y sus inversas.
4. Dibuja un recuadro de bordes redondeados sobre cada coincidencia.
5. Las palabras que no encuentra quedan marcadas como no encontradas.
6. Si quieres, guardas la imagen resultante. Si no, se descarta al cerrar el programa o al cargar otra sopa.

## Estructura

- `src/`: código del programa.
- `tests/`: pruebas automáticas y las soluciones esperadas de cada sopa de prueba.

Las imágenes de prueba de periódicos no se incluyen en el repositorio.

## Uso de IA para el desarrollo del proyecto
Uso Claude como apoyo de consulta durante el desarrollo del programa. No le pido que escriba código. Me ayuda a elegir herramientas, a entender conceptos, a planear la estructura del proyecto y el orden de trabajo, a explicar comandos de Git y de la terminal de Windows, y a revisar salidas que yo le pego, como estados de Git, diferencias entre archivos y archivos de configuración. Las decisiones de diseño y todo el código y los comandos que se ejecutan son míos. Claude no tiene acceso a mi computadora ni a GitHub: solo ve lo que pego en la conversación.

## Licencia

Este proyecto se distribuye bajo la licencia MIT. Consulta el archivo LICENSE.