# Ingenio

Aplicación nativa para iOS 17 o posterior con 100 puzles originales en español. Funciona sin red, sin cuentas y sin dependencias externas en ejecución.

## Jugar

Pulsa la portada para continuar o desliza los niveles para elegir cualquier puzle. Cada caso incluye una escena independiente que puedes plegar con **El misterio**. La bombilla ofrece dos pistas y el lápiz abre un bloc individual. El botón de flecha curva deshace el último paso y el circular reinicia el tablero. Pulsa **Comprobar** para validar el resultado y descubrir el desenlace y la explicación. En cualquier caso ya resuelto puedes volver a **Leer desenlace**.

Los diez niveles combinan acertijos y tableros. La progresión es editorial y se apoya en el tamaño, las restricciones y la longitud de las soluciones. La dificultad percibida puede variar entre modalidades.

La interfaz cambia de una a dos columnas a partir de 600 puntos. Las acciones y el progreso se guardan en el dispositivo y las notas se almacenan en el directorio de documentos de la app. Eliminar la app también elimina esos datos.

## Compilar

Abre `Ingenio.xcodeproj` en Xcode, selecciona el esquema **Ingenio** y un simulador de iPhone, y ejecuta con ⌘R.

Para instalar en un iPhone físico, configura una cuenta de desarrollador en Xcode y crea `Local.xcconfig` junto a `Signing.xcconfig` con tu equipo de Apple y un identificador de paquete propio. Git ignora el archivo local.

```xcconfig
DEVELOPMENT_TEAM = TU_EQUIPO
INGENIO_BUNDLE_ID = com.ejemplo.ingenio
```

## Verificar

Ejecuta ⌘U sobre un simulador para probar la carga del catálogo, los símbolos y el ajuste de las vistas. Para reproducir las soluciones y comprobar el historial desde la raíz del proyecto:

```sh
mkdir -p .build
swiftc Ingenio/Puzzle.swift Checks/main.swift -o .build/verify
.build/verify
```

El catálogo y las ilustraciones ya están incluidos en el proyecto. Para regenerarlos de forma opcional:

```sh
python3 Tools/catalog.py
uv run --with pillow python Tools/art.py
xcodegen generate
```

El generador comprueba restricciones y soluciones de los tableros mediante búsqueda, enumeración o construcción inversa. En los acertijos de texto combina cálculos, búsquedas finitas y respuestas razonadas. El verificador Swift prueba el motor con las soluciones guardadas. No mide la dificultad con jugadores.
