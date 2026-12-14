"""Spanish originals. Keep arithmetic checks and finite searches next to each riddle."""
from boards import board, boards
from mysteries import mysteries
from itertools import permutations, combinations, product
from math import comb, factorial, gcd, lcm, prod
import json
from pathlib import Path

stories=[]
def ask(title, symbol, question, result, hint, hint2, explanation, options=()):
    if isinstance(result,list):
        assert len(result)==1,(title,result)
        result=result[0]
    if options:
        solution=[options.index(result)]
    else:
        assert type(result)==int and result>=0
        solution=list(map(int,str(result)))
    stories.append(board('choice' if options else 'number',title,symbol,question,hint,hint2,explanation,solution,options=options))

# 1
ask('El faro de la bahía','light.beacon.max','El faro lanza un destello cada 5 segundos. Acabas de ver el primero. ¿Cuántos segundos pasarán desde ese primer destello hasta el cuarto?',(4-1)*5,
    'El primer destello ya ha ocurrido.','Cuenta los espacios entre cuatro marcas.','Del primero al segundo pasan 5 segundos, al tercero 10 y al cuarto 15. Solo hay tres intervalos.')
ask('Una carrera reñida','flag.checkered','A pocos metros de la meta adelantas a quien va en segundo lugar. Nadie más cambia de posición. ¿En qué puesto terminas?',2,
    'Fíjate en el puesto de quien acabas de adelantar.','¿Has llegado a adelantar a quien encabeza la carrera?','Ocupas el puesto de la persona que iba segunda. Quien iba en cabeza sigue delante.')
ask('El espejo del café','cup.and.saucer','Desde la calle lees «CAFÉ» en el cristal. Dentro, miras las mismas letras desde atrás. ¿Qué letra, aunque esté invertida, queda a tu izquierda del todo?','CAFÉ'[::-1][0],
    'Imagina las letras pegadas al cristal.','Al cambiar de lado se intercambian izquierda y derecha.','Desde dentro, el orden es É, F, A, C. La É queda a la izquierda.',list('CAFÉ'))
ask('Los gatos del patio','cat','En cada esquina de un patio cuadrado hay un gato. Cada uno ve a los otros tres. ¿Cuál es el menor número de gatos que puede haber en el patio?',4,
    'Dibuja el patio visto desde arriba.','Un mismo gato puede ser visto por varios compañeros.','Basta un gato en cada una de las cuatro esquinas. Los otros tres que ve cada uno ya están contados.')
ask('Dos manos','hand.raised','Un cajón contiene 6 guantes izquierdos y 6 derechos, todos de la misma talla y color. A oscuras, ¿cuántos debes sacar como mínimo para garantizar un par que puedas ponerte?',6+1,
    'Piensa en la peor suerte posible.','Podrías empezar sacando todos los de una mano.','Los seis primeros podrían ser izquierdos o todos derechos. El séptimo garantiza el par.')

# 2
ask('El último vagón','tram','El vagón cafetería es el quinto contando desde la locomotora y el tercero contando desde la cola. Sin incluir la locomotora, ¿cuántos vagones hay?',5+3-1,
    'Cuenta lo que hay delante y detrás del café.','El vagón central de tu cuenta aparece en ambos recuentos.','Hay cuatro delante del café, el propio café y dos detrás. En total, siete.')
ask('El papel doblado','doc','Doblas una hoja por la mitad y después otra vez por la mitad, haciendo coincidir los bordes. Perforas todas las capas con un solo agujero diminuto, lejos de pliegues y bordes. ¿Cuántos agujeros verás al desplegarla?',2**2,
    '¿Cuántas capas hay tras el primer doblez?','Cada doblez duplica el número de capas.','Se perforan cuatro capas. Como el agujero no toca ningún pliegue, las cuatro marcas quedan separadas.')
ask('La letra fugitiva','textformat','¿Qué letra aparece una vez en «minuto», dos en «momento» y ninguna en «hora»?',[c for c in 'mnot' if [w.count(c) for w in ['minuto','momento','hora']]==[1,2,0]][0],
    'Olvida el reloj y mira las palabras.','Solo dos letras se repiten en «momento».','La m aparece al principio de minuto, dos veces en momento y nunca en hora.',list('mnot'))
ask('El árbol del parque','tree','Hace cinco años, el árbol del parque tenía 12 años más que el que plantó Vera. Hoy el de Vera tiene 8 años. ¿Cuántos años tiene hoy el del parque?',8+12,
    'Los dos árboles han seguido creciendo.','La diferencia de edad se conserva.','El árbol del parque sigue siendo 12 años mayor. Hoy tiene 8 + 12 = 20 años.')
ask('Un martes de viaje','calendar','Un barco zarpa un martes al mediodía. Tras exactamente 100 días de navegación, ¿qué día de la semana será en el puerto de origen?',('Martes','Miércoles','Jueves','Viernes','Sábado','Domingo','Lunes')[100%7],
    'Cada siete días vuelve a ser martes.','Catorce semanas son 98 días.','Tras 98 días vuelve a ser martes. Dos días después es jueves.',['Domingo','Lunes','Miércoles','Jueves'])

# 3
ask('El reloj de la plaza','clock','Un reloj tarda 8 segundos desde la primera hasta la quinta campanada. El ritmo es constante. ¿Cuántos segundos tarda desde la primera hasta la duodécima?',8//4*11,
    'Hay menos silencios que campanadas.','Los ocho segundos se reparten entre cuatro intervalos.','Cada intervalo dura dos segundos. Entre doce golpes hay once intervalos, así que tarda 22 segundos.')
ask('Un corte limpio','scissors','Un listón recto debe quedar en 8 trozos iguales. Si cada corte tarda 3 minutos y solo puedes cortar un trozo a la vez, ¿cuántos minutos necesitas como mínimo?',7*3,
    'Ya empiezas con un trozo.','Cada corte añade solo uno al total.','Hacen falta siete cortes. A tres minutos por corte son 21 minutos.')
ask('La única verdad','shippingbox','Solo una de tres cajas contiene una joya. Una sola inscripción es cierta.\nA dice «Está en B».\nB dice «No está aquí».\nC dice «No está en A».\n¿Dónde está la joya?',[x for x in 'ABC' if sum([x=='B',x!='B',x!='A'])==1][0],
    'Busca dos frases que se contradigan siempre.','A y B ya aportan una verdad entre las dos.','A y B dicen cosas opuestas. La frase de C debe ser falsa, así que la joya está en A.',list('ABC'))
ask('Los patos y las cabras','bird','En el corral solo hay patos y cabras. Cuentas 11 cabezas y 30 patas. Todos tienen sus patas completas. ¿Cuántas cabras hay?',[x for x in range(12) if 4*x+2*(11-x)==30],
    'Imagina que todos son patos.','Once patos tendrían 22 patas. Cada cambio a cabra añade dos.','Sobran ocho patas respecto a once patos. Dos por cabra dan cuatro cabras.')
ask('La torre de caracoles','leaf','Un caracol sube 4 metros cada día y resbala 2 cada noche. Sale al amanecer desde la base de un muro de 12 metros. ¿En qué día alcanza por primera vez la cima?',next(d for d in range(1,10) if (d-1)*2+4>=12),
    'El último día ya no importa lo que ocurra de noche.','Calcula cuándo amanece a 8 metros.','Después de cuatro noches está a 8 metros. Durante el quinto día sube los cuatro restantes.')

# 4
ask('El escaparate','tag','Un sombrero y una cinta cuestan juntos 44 €. El sombrero cuesta 36 € más que la cinta. ¿Cuántos euros cuesta la cinta?',[x for x in range(45) if x+x+36==44],
    'Si la cinta costara 8 €, ¿cuánto costaría el conjunto?','Quita el suplemento del sombrero y reparte lo restante.','Sin los 36 € de diferencia quedan 8 € para dos partes iguales. La cinta vale 4 € y el sombrero 40 €.')
ask('La esfera invertida','clock','En un espejo vertical ves las agujas de un reloj de doce horas como si fueran las 3:40. ¿Qué hora marca el reloj real?',f'{(720-220)//60}:{(720-220)%60:02}',
    'El eje del espejo pasa por el 12 y el 6.','La aguja de los minutos se refleja del 8 al 4.','El reflejo y la hora real suman doce horas. A las 8:20, el minutero apunta al 4 y la aguja corta está entre el 8 y el 9.',['9:20','8:40','8:20','9:40'])
ask('La fila del cine','ticket','Hay 20 butacas numeradas del 1 al 20 en una fila. Primero se ocupan los múltiplos de 2 y después los de 3 que seguían vacíos. ¿Cuántas butacas quedan libres?',sum(i%2!=0 and i%3!=0 for i in range(1,21)),
    'Los múltiplos de seis están en los dos grupos.','De los diez impares, elimina los que sean múltiplos de tres.','Quedan libres 1, 5, 7, 11, 13, 17 y 19. Son siete butacas.')
ask('El cubo azul','cube','Pintas las seis caras de un cubo y lo divides en 27 cubitos iguales en una cuadrícula de 3 × 3 × 3. ¿Cuántos cubitos tienen exactamente dos caras pintadas?',sum(sum(x in [0,2] for x in p)==2 for p in product(range(3),repeat=3)),
    'Distingue esquinas, aristas y centros.','Las esquinas tienen tres caras pintadas. Mira el centro de cada arista.','Cada una de las doce aristas tiene un cubito central con dos caras pintadas.')
ask('El ferry','ferry','Dos ferris salen juntos a las 9:00. Uno vuelve a salir cada 18 minutos y el otro cada 24. ¿Cuántos minutos pasarán hasta su siguiente salida conjunta?',lcm(18,24),
    'Busca un tiempo que sea un número entero de vueltas de ambos.','Escribe los primeros múltiplos de 24.','24 y 48 no son múltiplos de 18. El 72 sí lo es. Coinciden tras cuatro vueltas y tres vueltas, respectivamente.')

# 5
ask('La página perdida','book','Al abrir un libro, los números de las dos páginas enfrentadas suman 157. La izquierda es par y la derecha impar. ¿Qué número tiene la página izquierda?',[i for i in range(0,157,2) if i+i+1==157],
    'Son números consecutivos.','Si quitas uno a la página derecha, tendrías dos iguales.','Al restar uno quedan 156, el doble de la izquierda. Las páginas son 78 y 79.')
ask('La caja de fruta','leaf','Tres cajas contienen, respectivamente, solo peras, solo manzanas o una mezcla de ambas. Sus etiquetas «Peras», «Manzanas» y «Mezcla» están todas mal. ¿De qué caja sacarías una sola fruta sin mirar para poder corregirlas todas?','Mezcla',
    'Una de las etiquetas te garantiza que dentro solo hay una clase de fruta.','La que pone «Mezcla» no puede contener una mezcla.','Saca una de «Mezcla». Si es pera, esa caja es de peras. La etiquetada «Manzanas» tiene que ser la mezcla y la otra contiene manzanas. Si sale manzana, invierte el razonamiento.',['Peras','Manzanas','Mezcla','Cualquiera'])
ask('La cena de gala','fork.knife','Todos los asistentes a una cena brindan una vez con cada uno de los demás. Se oyen 36 choques de copas, uno por pareja. ¿Cuántos asistentes hay?',[n for n in range(2,38) if comb(n,2)==36],
    'Cada choque incluye a dos personas.','Si hay n asistentes, cada uno participa en n − 1 choques.','Hay 72 participaciones en los 36 choques. Como 9 × 8 = 72, hay nueve asistentes.')
ask('Un atajo entre plazas','map','Para llegar al mercado debes avanzar tres calles hacia el este y dos hacia el norte, en cualquier orden. La cuadrícula está completa. ¿Cuántos recorridos mínimos diferentes existen?',comb(5,2),
    'Todos los recorridos mínimos tienen cinco pasos.','Elige en qué dos posiciones vas al norte.','Hay cinco opciones para un paso al norte y cuatro para el otro. Dividimos entre dos porque intercambiarlos da la misma ruta. Son diez.')
ask('Las agujas del museo','clock','Son exactamente las 4:20 en un reloj de agujas que avanzan de forma continua. ¿Cuántos grados mide el ángulo menor entre ellas?',abs(4*30+20//2-20*6),
    'La aguja de las horas no está exactamente sobre el 4.','En una hora recorre 30 grados. ¿Qué fracción de hora ha pasado?','El minutero está en el 4. La aguja corta ya ha recorrido un tercio de los 30 grados hacia el 5. La separación es de 10 grados.')

# 6
ask('Las baldosas del patio','square.grid.3x3','Un patio cuadrado tiene una franja exterior de baldosas negras de una baldosa de ancho. Las demás son blancas. Todas son iguales y hay 36 negras. ¿Cuántas blancas hay?',[n*n for n in range(1,36) if (n+2)**2-n*n==36],
    'Cuenta las esquinas una vez.','Quita las cuatro esquinas negras y reparte el resto entre los cuatro lados.','Quedan 32 negras, ocho junto a cada lado blanco. El interior mide 8 × 8, así que hay 64 blancas.')
ask('Dos velas','flame','Dos velas de igual altura arden a ritmos constantes. Una se consume en 4 horas y la otra en 6. Las enciendes a la vez. ¿Tras cuántas horas será la segunda el doble de alta que la primera?',[t for t in range(5) if 12-2*t==2*(12-3*t)],
    'Imagina que ambas miden 12 centímetros.','Una pierde 3 centímetros por hora y la otra pierde 2.','Tras tres horas quedan 3 y 6 centímetros. La segunda mide el doble.')
ask('Los faroles del paseo','lightbulb','Hay 40 faroles apagados, numerados del 1 al 40. Pasan 40 personas. La primera cambia el estado de todos, la segunda el de los múltiplos de 2 y así hasta la última, que cambia solo el 40. ¿Cuántos quedan encendidos?',sum(sum(i%d==0 for d in range(1,i+1))%2 for i in range(1,41)),
    'Cada farol cambia una vez por cada divisor de su número.','Los divisores forman parejas, salvo cuando un número es un cuadrado perfecto.','Solo los cuadrados tienen un número impar de divisores. Quedan encendidos 1, 4, 9, 16, 25 y 36. Son seis.')
ask('El peso falso','scalemass','Una de 27 monedas aparentemente idénticas pesa menos que las demás, que pesan lo mismo. Con una balanza de dos platillos, ¿cuántas pesadas necesitas como mínimo para garantizar que la encuentras?',next(t for t in range(10) if 3**t>=27),
    'La balanza puede dar tres resultados distintos.','Divide las monedas en tres grupos iguales. Compara dos de ellos.','Si empatan, la falsa está en el tercer grupo. Si no, está en el más ligero. Repite con 9 y con 3. Tres pesadas bastan y dos solo distinguirían nueve casos.')
ask('Una edad caprichosa','calendar','Anteayer tenía 17 años y el año que viene cumpliré 20. Si ambas cosas son ciertas, ¿qué día es hoy?','1 de enero',
    'Un cambio de año tiene que caber entre anteayer y hoy.','El cumpleaños fue ayer, justo al terminar el año.','Hoy es 1 de enero. El 30 de diciembre tenía 17, el 31 cumplí 18, este año cumpliré 19 y el siguiente 20.',['30 de diciembre','31 de diciembre','1 de enero','2 de enero'])

# 7
ask('La librería','books.vertical','Una imprenta numera todas las páginas desde la 1, sin ceros iniciales. Para ello usa 792 dígitos en total. ¿Cuántas páginas tiene el libro?',[n for n in range(1,500) if sum(len(str(i)) for i in range(1,n+1))==792],
    'Separa números de una, dos y tres cifras.','Las primeras 99 páginas consumen 189 dígitos.','Quedan 603 dígitos para 201 páginas de tres cifras. Sumando las primeras 99 hay 300 páginas.')
ask('El tren y el túnel','tram','Un tren de velocidad constante tarda 9 segundos en pasar por completo ante un poste y 27 en cruzar por completo un túnel de 360 metros, desde que entra la cabeza hasta que sale la cola. ¿Cuántos metros mide el tren?',360*9//(27-9),
    'Al pasar ante el poste recorre su propia longitud.','Resta los tiempos para aislar los 360 metros.','Recorre 360 metros en 18 segundos. A 20 metros por segundo, en los nueve segundos del poste avanza 180 metros.')
ask('Los seis asientos','person.3','Seis amigos se sientan en una mesa redonda. ¿De cuántas maneras pueden hacerlo si Inés y Leo no quieren quedar juntos? Girar la mesa no cambia la disposición, reflejarla sí.',sum(p[0]!=1 and p[-1]!=1 for p in permutations(range(1,6))),
    'Fija a Inés en un asiento para evitar contar giros.','Quedan tres sitios posibles para Leo.','Fijada Inés, Leo tiene tres opciones. Los otros cuatro pueden ordenarse de 24 formas. Son 3 × 24 = 72.')
ask('El cajón de calcetines','basket','En un cajón hay 10 calcetines de cada uno de cuatro colores. ¿Cuántos hay que sacar a oscuras como mínimo para garantizar tres pares en total? Cada par debe ser del mismo color, pero los tres pares pueden ser de colores distintos.',1+max(sum(p) for p in product(range(11),repeat=4) if sum(x//2 for x in p)<3),
    'Separa los pares ya formados de los calcetines sueltos.','Puedes tener dos pares completos y un calcetín suelto de cada color.','Con ocho podrías tener 5, 1, 1 y 1, solo dos pares. Con nueve y como máximo cuatro sueltos, necesariamente hay al menos tres pares.')
ask('El puente de niebla','flashlight.on.fill','Cuatro personas tardan 1, 2, 7 y 10 minutos en cruzar un puente. Solo caben dos a la vez y deben llevar la única linterna en cada cruce. Una pareja tarda lo que la más lenta. ¿Cuál es el mínimo total de minutos para pasar todos al otro lado?',min(2+1+10+2+2,10+1+7+1+2),
    'Conviene que las dos más lentas compartan trayecto.','Envía primero a las dos más rápidas y haz volver a la de un minuto.','Cruzan 1 y 2, vuelve 1, cruzan 7 y 10, vuelve 2, cruzan 1 y 2. Son 2 + 1 + 10 + 2 + 2 = 17 minutos. Llevar a los lentos por separado costaría al menos 21.')

# 8
ask('El mosaico diagonal','square.split.diagonal','Sobre una pared de 15 baldosas de ancho y 9 de alto trazas una diagonal entre esquinas opuestas. ¿Cuántas baldosas atraviesa por su interior? Tocar solo una esquina no cuenta.',15+9-gcd(15,9),
    'Cada vez que cruzas una línea entras en una baldosa nueva, salvo cruces simultáneos.','Divide la diagonal en tres tramos idénticos de 5 por 3.','En cada tramo cruzas cuatro líneas verticales y dos horizontales sin coincidencias internas. Con la baldosa inicial son siete por tramo, 21 en total.')
ask('El billete borrado','ticket','Un billete lleva un número de tres cifras distintas. La suma de sus cifras es 15. Al invertirlo, el número disminuye en 396. La cifra central es la menor de las tres. ¿Cuál es el menor número posible?',min(100*a+10*b+c for a,b,c in permutations(range(10),3) if a+b+c==15 and 99*(a-c)==396 and b<min(a,c)),
    'La diferencia al invertir solo depende de los extremos.','La centena supera en 4 a la unidad. Prueba unidades de menor a mayor.','Si la unidad es u, la centena es u + 4 y el centro es 11 − 2u. Para que el centro sea menor que u, la unidad mínima es 4. Resulta 834.')
ask('La carrera circular','figure.run','Dos corredores parten juntos de la misma línea y corren en el mismo sentido. Dan una vuelta en 72 y 90 segundos respectivamente. Corren sin parar a velocidad constante. ¿Cuántas vueltas habrá completado el más rápido cuando alcance por primera vez al otro por detrás?',90//(90-72),
    'Cuando lo alcance llevará exactamente una vuelta de ventaja.','En cada vuelta rápida el otro recorre cuatro quintos de vuelta.','Gana un quinto de vuelta cada vez. Al completar cinco vueltas, el otro ha hecho cuatro.')
ask('Entre dos dados','dice','Lanzas dos dados normales e independientes. Te dicen con certeza que al menos uno ha salido 6. Entre los resultados ordenados compatibles con esa información, ¿cuántos suman más de 9?',sum(max(a,b)==6 and a+b>9 for a,b in product(range(1,7),repeat=2)),
    'Cuenta por separado los casos en que el primer dado es 6 y los que tienen un 6 en el segundo.','El doble seis aparece en ambas listas.','Sirven (6,4), (6,5), (6,6), (4,6) y (5,6). Hay cinco resultados distintos.')
ask('La isla de los veraces','bubble.left.and.bubble.right','En una isla cada persona siempre miente o siempre dice la verdad. A dice «B miente». B dice «C y D son del mismo tipo». C dice «A dice la verdad». D dice «Exactamente dos de los cuatro mienten». ¿Cuántos dicen la verdad?',[sum(p) for p in product([False,True],repeat=4) for a,b,c,d in [p] if a!=b and b==(c==d) and c==a and d==(sum(p)==2)],
    'A y C son del mismo tipo. B es del contrario.','Si A mintiera, B sería veraz y D sería del mismo tipo que C.','Si A miente, también mienten C y D, y solo B dice la verdad. Si A fuese veraz, C también lo sería y B mentiría, por lo que D mentiría. Eso dejaría justo dos mentirosos y haría verdadera la frase de D, una contradicción.')

# 9
ask('Las cajas del puerto','shippingbox','Al agrupar las cajas del muelle de 5 en 5 sobran 4. De 7 en 7 sobran 6 y de 9 en 9 sobran 8. Hay más de 400 y menos de 800. ¿Cuántas hay?',[x for x in range(401,800) if x%5==4 and x%7==6 and x%9==8],
    'Todos los restos se quedan a uno de completar un grupo.','Con una caja extra, el total sería múltiplo de 5, 7 y 9.','El mínimo común múltiplo es 315. En el intervalo buscado solo cabe 630. Retira la caja extra y quedan 629.')
ask('Las dos esferas','building.2','Dos esferas idénticas se rompen al caer desde cierto piso o uno superior, y sobreviven sin daño por debajo. El primer piso peligroso puede ser cualquiera del 1 al 100, o ninguno. ¿Cuál es el mínimo número de lanzamientos que garantiza descubrirlo en el peor caso?',next(n for n in range(100) if n*(n+1)//2>=100),
    'Tras romper una esfera solo puedes avanzar de piso en piso.','Con n intentos empieza en el piso n. Si sobrevive, avanza n − 1 pisos más, luego n − 2…','Con n intentos se cubren como máximo n + (n − 1) + … + 1 pisos. Tras cada salto quedan intentos para revisar su intervalo si se rompe la primera esfera. Con 13 cubres 91 pisos y con 14 cubres 105. Se necesitan 14.')
ask('El tablero mutilado','square.grid.3x3','A un tablero de ajedrez de 8 × 8 le quitas dos esquinas diagonalmente opuestas. ¿Cuál es el máximo de fichas de dominó de 1 × 2 que caben sin solaparse ni salir del tablero, alineadas con la cuadrícula?',6*4+2*3,
    'No basta con dividir el área entre dos.','Ambas esquinas tienen el mismo color. Cada ficha cubre una casilla de cada color.','Solo quedan 30 casillas de uno de los colores. Caben 30 fichas, cuatro horizontales en cada fila interior y tres en cada fila extrema.')
ask('Los cuatro sobres','envelope','Cuatro cartas diferentes se reparten al azar entre sus cuatro sobres, una en cada uno. ¿Cuántos repartos hacen que ninguna carta esté en su sobre?',sum(all(i!=a for i,a in enumerate(p)) for p in permutations(range(4))),
    'Sigue a cada carta hasta el sobre que ocupa y continúa con la carta que debía ir allí.','O bien se intercambian dos parejas, o bien las cuatro forman un ciclo.','Hay tres maneras de emparejar las cartas para dos intercambios. En un ciclo de cuatro, fija la primera y ordena las otras tres de seis maneras. Total, nueve.')
ask('El reloj perezoso','clock','Un reloj de doce horas pierde exactamente 5 minutos por cada hora real. Se ajusta al mediodía. ¿Cuántas horas reales pasarán hasta que sus dos agujas vuelvan a mostrar juntas la hora correcta por primera vez?',720//5,
    'No necesita perder un día entero.','La esfera repite su posición cada 720 minutos de retraso.','Para coincidir otra vez debe acumular 12 horas de retraso. A cinco minutos por hora real tarda 720 ÷ 5 = 144 horas.')

# 10
ask('Los nueve sellos','seal','Coloca las cifras del 1 al 9 sin repetir para formar un número de nueve cifras. Sus dos primeras cifras deben formar un múltiplo de 2, las tres primeras uno de 3, y así hasta las nueve. ¿Qué número es?',[int(''.join(p)) for p in permutations('123456789') if all(int(''.join(p[:i]))%i==0 for i in [5,2,4,3,6,8,7,9])],
    'Las posiciones pares deben contener las cuatro cifras pares. En el centro va el 5.','La cuarta cifra es 2 o 6 porque la tercera es impar. La sexta es 4 u 8 por la suma de las cifras cuarta, quinta y sexta.','El 5 va en el centro y las pares ocupan los puestos pares. Al exigir divisibilidad por 4 y 6 se reducen las parejas centrales. Prueba después 8 y 7. Solo queda 381654729. Sus prefijos divididos por 2 a 9 dan 19, 127, 954, 7633, 63609, 545221, 4770684 y 42406081.')
ask('La moneda del rey','centsign.circle','Hay 100 monedas en una fila. Dos jugadores alternan turnos y en cada turno retiran 1, 3 o 4 monedas. Gana quien se lleva la última. Ambos juegan de forma óptima. ¿Cuántas monedas debes retirar al empezar para asegurar la victoria?','No puedo ganar',
    'Anota las cantidades con las que pierde quien empieza, comenzando por 0.','Las primeras posiciones perdedoras son 0, 2, 7 y 9. Busca un ciclo de siete.','Pierde quien recibe una cantidad con resto 0 o 2 al dividir por 7. Desde esos restos todos los movimientos salen del grupo, y desde cualquier otro resto se puede volver a él. Como 100 deja resto 2, no hay salida ganadora.',['1','3','4','No puedo ganar'])
ask('La última matrícula','car','Una matrícula de cuatro cifras empieza por una cifra distinta de cero. Al multiplicar su número por 4, se obtiene el número escrito al revés, también de cuatro cifras. ¿Cuál es la matrícula?',[n for n in range(1000,2500) if str(n*4)==str(n)[::-1]],
    'La primera cifra solo puede ser 1 o 2. Como también es la última del producto, es par.','Debe empezar por 2 y terminar en 8. Estudia las llevadas al multiplicar por 4.','Los extremos son 2 y 8. El 8 genera una llevada de 3. La segunda cifra no puede pasar de 2 para no llevar al millar, y debe ser impar porque recibe esa llevada en el producto. Es 1. Probando la cifra restante resulta 2178 × 4 = 8712.')
ask('Un banquete imposible','fork.knife','Nueve comensales se sientan en una mesa circular con asientos fijos. Cada uno elige a la vez el pan de su izquierda o el de su derecha. Hay un pan entre cada pareja de vecinos. ¿En cuántas de las 512 elecciones conjuntas quedan exactamente dos panes sin elegir?',sum(len({(i+x)%9 for i,x in enumerate(p)})==7 for p in product([0,1],repeat=9)),
    'Un pan sin elegir aparece cuando los dos vecinos se alejan de él.','Dos panes vacíos implican dos con doble demanda. Al recorrer la mesa hay cuatro cambios de sentido.','Elige cuatro de las nueve fronteras para cambiar entre izquierda y derecha. Los cambios alternan dos huecos y dos conflictos. Hay 126 grupos de cuatro fronteras y dos sentidos de inicio. Total, 252.')
ask('El último cofre','lock','Una fila de 12 cofres cerrados contiene exactamente 4 con oro. Sabes que no hay dos con oro juntos y que al menos uno de los dos extremos tiene oro. ¿Cuántas distribuciones distintas son posibles?',sum(all(b-a>1 for a,b in zip(p,p[1:])) and (p[0]==0 or p[-1]==11) for p in combinations(range(12),4)),
    'Cuenta primero sin la condición de los extremos y luego resta los casos que no la cumplen.','Reserva un hueco tras cada uno de los tres primeros cofres con oro. Esto reduce la fila de 12 a 9 posiciones útiles.','Al comprimir los tres huecos obligatorios, eliges 4 de 9 posiciones, 126 formas. Si ambos extremos están vacíos, la misma cuenta en 10 cofres da 4 de 7, es decir, 35. Quedan 126 − 35 = 91.')
assert len(stories)==50
# The last two riddles combine the largest number of constraints.
stories.append(stories.pop(45))
catalog=[]
for level in range(10):
    riddles=stories[level*5:level*5+5]
    for r,b in zip(riddles,boards(level)):
        catalog.extend([r,b])
for i,item in enumerate(catalog,1):
    item['id']=i
    item['scene'],item['ending']=mysteries[item['title']]
assert len(mysteries)==len(catalog)==100
assert len(set(p['title'] for p in catalog))==100
(Path(__file__).resolve().parents[1]/'Ingenio'/'Puzzles.json').write_text(json.dumps(catalog,ensure_ascii=False,indent=2))
for p in catalog:
    if p['kind']=='number':print(p['id'],p['title'],''.join(map(str,p['solution'])))
