"""Generate deterministic boards and solve them before bundling."""
from itertools import combinations, permutations, product
from collections import deque
from random import Random
from math import prod

rng = Random(1808)
def board(kind, title, symbol, question, hint, hint2, explanation, solution, size=0, data=(), target=(), options=()):
    return dict(kind=kind, title=title, symbol=symbol, question=question,
                hints=[hint, hint2], explanation=explanation, solution=list(solution),
                size=size, data=list(data), target=list(target), options=list(options))

def cell(n, i):
    return chr(65+i%n)+str(i//n+1)

def path(n, steps):
    return ' → '.join(cell(n,i) for i in steps)

def neighbors(n,i):
    for j in (i-n,i+n,i-1,i+1):
        if 0<=j<n*n and abs(i%n-j%n)+abs(i//n-j//n)==1:
            yield j

def bfs(start, moves, goal):
    seen={start}
    queue=deque([(start,[])])
    while queue:
        s, history=queue.popleft()
        if goal(s):
            return history
        for action,t in moves(s):
            if t not in seen:
                queue.append((t,history+action))
                seen.add(t)

def lights(k):
    n=[3,3,4,5,5][k]
    limit=[1,3,5,8,11][k]
    def mask(s):
        m=0
        for i in s:
            for j in [i,*neighbors(n,i)]:
                m ^= 1<<j
        return m
    # Row chasing enumerates every possible first row and forces all later rows.
    def solutions(m):
        for bits in range(1<<n):
            taps=[i for i in range(n) if bits>>i&1]
            rest=m^mask(taps)
            for i in range(n*n-n):
                if rest>>i&1:
                    rest ^= mask([i+n])
                    taps.append(i+n)
            if not rest:
                yield taps
    while True:
        m=mask(rng.sample(range(n*n),limit))
        s=min(solutions(m),key=len)
        if len(s)==limit: break
    return board('lights',['La última farola','Noche en el muelle','Las luciérnagas','El viejo teatro','Eclipse total'][k],'lightbulb',
        f'Apaga todas las luces en {limit} '+('toque.' if limit==1 else 'toques o menos.')+' Al tocar una casilla, cambian de estado esa luz y sus vecinas horizontales y verticales.',
        'En un borde, parte de la cruz que forma un toque queda fuera del tablero.' if k==0 else 'Pulsar dos veces la misma casilla anula el efecto. El orden de los toques da igual.',
        ('Busca la luz que tiene otras dos encendidas a su lado.' if k==0 else 'Prueba en '+cell(n,s[0])+'. Después de resolver la primera fila de toques, pulsa debajo de cada luz que siga encendida en la fila anterior.'),
        'Cada luz encendida debe cambiar un número impar de veces. Las apagadas, un número par. Pulsa '+path(n,s)+'.',s,n,[(m>>i)&1 for i in range(n*n)],[limit])

def line(k):
    names=['Alba','Bruno','Cora','Dani','Eva','Félix','Gala','Hugo'][:4+k]
    n=len(names)
    order=rng.sample(range(n),n)
    rules=[]
    def add(rule, text):
        if rule(order): rules.append((rule,text))
    for a,b in permutations(range(n),2):
        x,y=names[a],names[b]
        add(lambda p,a=a,b=b:p.index(b)==p.index(a)+1,f'{x} va justo antes que {y}.')
        add(lambda p,a=a,b=b:p.index(a)<p.index(b),f'{x} va antes que {y}.')
        if k:
            add(lambda p,a=a,b=b:abs(p.index(a)-p.index(b))==2,f'Entre {x} y {y} hay una sola persona.')
            add(lambda p,a=a,b=b:abs(p.index(a)-p.index(b))>1,f'{x} y {y} no van juntos.')
        if k>=2:
            add(lambda p,a=a,b=b:p.index(a)+p.index(b)==n-1,f'{x} está tan cerca del inicio como {y} del final.')
    for a,x in enumerate(names):
        add(lambda p,a=a:p[0]==a,f'{x} va en primer lugar.')
        add(lambda p,a=a:a not in (p[-1],p[0]),f'{x} no está en los extremos.')
    all_orders=list(permutations(range(n)))
    while True:
        rng.shuffle(rules)
        possible=all_orders
        clues=[]
        for r,t in rules:
            valid=[p for p in possible if r(p)]
            if len(valid)<len(possible):
                possible=valid
                clues.append((r,t))
            if len(valid)==1:break
        for c in clues.copy():
            if sum(all(r(p) for r,t in clues if t!=c[1]) for p in all_orders)==1:
                clues.remove(c)
        if len(clues)>=n-1 and (k<2 or all('primer lugar' not in t for r,t in clues)): break
    assert possible==[tuple(order)]
    return board('line',['La cola del cine','La foto de grupo','El desfile','Turnos de guardia','La gran final'][k],'person.3',
        'Ordena de izquierda a derecha, del primer puesto al último.\n'+'\n'.join('• '+t for r,t in clues),
        'Agrupa a quienes van seguidos. Prueba a mover el bloque sin cambiar su orden.',f'{names[order[0]]} ocupa el primer puesto y {names[order[-1]]}, el último.',
        'El único orden que cumple todas las pistas es '+' → '.join(names[i] for i in order)+'.',order,options=names)

def trail(k):
    n=[3,4,5,6,6][k]
    length=[8,13,20,26,30][k]
    while True:
        cells=[rng.randrange(n*n)]
        while len(cells)<length:
            near=[i for i in neighbors(n,cells[-1]) if i not in cells]
            if not near:break
            cells.append(rng.choice(near))
        if len(cells)!=length:continue
        region=set(cells)
        def walk(i,left):
            if i==cells[-1]:return int(not left)
            count=0
            for j in neighbors(n,i):
                if j in left:
                    count+=walk(j,left-{j})
                    if count>1:break
            return count
        if walk(cells[0],region-{cells[0]})==1:break
    return board('trail',['Huellas en la nieve','El cartero','El invernadero','La galería secreta','El laberinto de sal'][k],'point.topleft.down.to.point.bottomright.curvepath',
        'Desde el punto de partida, recorre todas las casillas libres una sola vez. Termina en la bandera. Toca la siguiente casilla en horizontal o vertical. Las cruces bloquean el paso.',
        'Reserva una salida para cada rincón. Si entras en una zona y cierras el paso de vuelta, tendrás que acabar allí.',
        'El recorrido empieza así: '+path(n,cells[:max(3,length//3)])+'.',
        'Para no aislar ninguna casilla, sigue este recorrido: '+path(n,cells)+'.',cells[1:],n,sorted(set(range(n*n))-region),[cells[0],cells[-1]])

def coins(k):
    n=[6,8,9,10,12][k]
    count=2+k
    while True:
        nums=rng.sample(range(1,[12,21,36,51,81][k]),n)
        s=rng.sample(range(n),count)
        goal=sum(nums[i] for i in s)
        if min(nums)*count<goal and sum(sum(nums[i] for i in c)==goal for c in combinations(range(n),count))==1 and max(nums)<goal and set(s)!=set(sorted(range(n),key=lambda i:nums[i])[:count]):break
    return board('coins',['El franqueo','Las pesas del mercado','El pago exacto','La caja fuerte','Un trato de oro'][k],'scalemass',
        f'Escoge exactamente {count} fichas que sumen {goal}. Puedes usar cada ficha una sola vez.',
        'Resta del objetivo la ficha que quieras probar. ¿Puedes formar el resto con las fichas que te quedan?',
        f'Incluye la ficha de {nums[s[0]]}. Quedan {goal-nums[s[0]]} puntos por reunir.',
        'La única combinación es '+' + '.join(str(nums[i]) for i in s)+f' = {goal}.',s,data=nums,target=[count,goal])

def jars(k):
    cap,goal=[((5,3,2),1),((8,5,3),4),((13,8,5),4),((17,12,5),6),((23,14,9),16)][k]
    def moves(s):
        for i,j in permutations(range(3),2):
            t=list(s)
            amount=min(s[i],cap[j]-s[j])
            t[i]-=amount
            t[j]+=amount
            yield [i,j],tuple(t)
    s=bfs((cap[0],0,0),moves,lambda t:goal in t)
    pours=['ABC'[a]+' → '+'ABC'[b] for a,b in zip(s[::2],s[1::2])]
    return board('jars',['Un litro de limonada','El reparto de aceite','La bodega','La fuente de cobre','El último trasvase'][k],'drop',
        f'Consigue exactamente {goal} '+('litro' if goal==1 else 'litros')+' en cualquier jarra. Toca primero el origen y luego el destino. El agua pasa hasta que se vacía una o se llena la otra. No puedes tirar ni añadir agua.',
        'Crea una pequeña diferencia entre dos cantidades. Aprovecha el espacio que queda en una jarra a medio llenar para medir lo que viertes.',
        'Empieza con estos trasvases: '+', '.join(pours[:max(2,len(pours)//3)])+'.',
        f'Puedes conseguirlo en {len(pours)} trasvases. '+', '.join(pours)+'.',s,data=cap,target=[goal])

def mosaic(k):
    n=[3,3,4,5,6][k]
    while True:
        values=[rng.randint(1,[6,4,5,6,7][k]) for _ in range(n*n)]
        chosen=rng.sample(range(n*n),n*n//2)
        totals=[sum(values[i] for i in chosen if i//n==r) for r in range(n)]+[sum(values[i] for i in chosen if i%n==c) for c in range(n)]
        if min(totals)==0:continue
        rows=[[row for row in product([0,1],repeat=n) if sum(a*b for a,b in zip(row,values[r*n:]))==totals[r]] for r in range(n)]
        if not [1,2,4,12,40][k]<=prod(map(len,rows))<50000:continue
        def count(r,left):
            if r==n:return int(not any(left))
            answers=0
            for row in rows[r]:
                t=[v-a*b for v,a,b in zip(left,row,values[r*n:])]
                if min(t)>=0: answers+=count(r+1,t)
                if answers>1:break
            return answers
        if count(0,totals[n:])==1:break
    chosen.sort()
    return board('mosaic',['El ábaco','Cuentas cruzadas','Las vidrieras','Libros de cuentas','La cámara de ámbar'][k],'square.grid.3x3',
        'Marca números hasta que la suma de cada fila y cada columna coincida con su objetivo en el margen. Cada número marcado cuenta en ambas direcciones.',
        'Busca una línea con una sola combinación posible. Si una cifra supera el objetivo, puedes descartarla.',
        'En la primera fila marca solo '+', '.join(cell(n,i) for i in chosen if i<n)+'.',
        'Al cruzar las sumas de filas y columnas solo queda una selección: '+', '.join(cell(n,i) for i in chosen)+'.',chosen,n,values,totals)

def code(k):
    n=[3,3,4,4,5][k]
    digits=range(1,[5,7,7,9,10][k])
    pool=list(permutations(digits,n))
    def score(p,g):
        correct=sum(a==b for a,b in zip(p,g))
        return correct,len(set(p)&set(g))-correct
    secret=rng.choice(pool)
    candidates=pool
    clues=[]
    while len(candidates)>1:
        g=rng.choice(pool)
        hit=score(secret,g)
        if hit[0]>=n-1 or (k>1 and sum(hit)<2):continue
        valid=[p for p in candidates if score(p,g)==hit]
        if len(valid)<len(candidates):
            clues.append(g+hit)
            candidates=valid
    for clue in clues.copy():
        if sum(all(score(p,c[:n])==c[n:] for c in clues if c!=clue) for p in pool)==1:
            clues.remove(clue)
    assert candidates==[secret]
    return board('code',['La taquilla','El maletín','Cerradura de latón','Clave del telégrafo','El criptógrafo'][k],'lock',
        f'Deduce la clave de {n} cifras distintas del 1 al {max(digits)}. Para cada intento, «Bien» indica cifras en su sitio y «Fuera», cifras correctas en otro lugar. Los recuentos son exactos.',
        'Suma las dos columnas de cada intento para saber cuántas cifras de esa fila aparecen en la clave.',
        f'La primera cifra es {secret[0]}. Táchala de los recuentos de cada intento que la incluya.',
        'La única clave compatible es '+''.join(map(str,secret))+'. Comprueba los aciertos de cada fila contando primero las posiciones exactas y luego las demás coincidencias.',
        secret,n,[x for c in clues for x in c],[max(digits)])

def queens(k):
    n=k+4
    def safe(p):
        return all(len({i+sign*c for i,c in enumerate(p)})==n for sign in (-1,1))
    options=[{i*n+c for i,c in enumerate(p)} for p in permutations(range(n)) if safe(p)]
    s=rng.choice(options)
    walls=[]
    while len(options)>1:
        i=rng.choice(sorted(set.union(*options)-s))
        walls.append(i)
        options=[p for p in options if i not in p]
    assert options==[s]
    return board('queens',['La corte','Las torres del valle','El salón de baile','La noche de las reinas','El consejo real'][k],'crown',
        f'Coloca {n} reinas, una por fila y por columna. No pueden compartir ninguna diagonal, ni siquiera a distancia. Las cruces son casillas prohibidas y no cortan las diagonales.',
        'Prueba primero en la fila con menos huecos. Cada reina descarta una columna entera y dos diagonales.',
        'La primera fila lleva una reina en '+cell(n,min(s))+'.',
        'La única colocación con columnas y diagonales distintas es '+', '.join(cell(n,i) for i in sorted(s))+'.',sorted(s),n,walls,[n])

def ice(k):
    n=4+k
    distance=[3,5,7,10,14][k]
    while True:
        free=set(rng.sample(range(n*n),int(n*n*.77)))
        start,end=rng.sample(sorted(free),2)
        def moves(i):
            for d in (-n,-1,n,1):
                j=i
                while j+d in free and j+d in neighbors(n,j):
                    j+=d
                if j!=i:yield [j],j
        s=bfs(start,moves,lambda i:i==end)
        if s and len(s)==distance:break
    return board('ice',['Lago helado','La pista de curling','El témpano','El mar de cristal','A la deriva'][k],'snowflake',
        f'Llega a la bandera en {distance} deslizamientos o menos. Toca uno de los destinos señalados. Solo te detienen los bordes y las rocas. Pasar por la bandera sin parar no cuenta.',
        'Trabaja desde la bandera hacia atrás. ¿Contra qué obstáculo puedes frenar para quedarte justo en ella?',
        'Empieza por '+path(n,s[:max(1,distance//3)])+'.',
        'Una ruta mínima, indicando dónde frenar en cada turno: '+path(n,[start]+s)+'.',s,n,sorted(set(range(n*n))-free),[start,end,distance])

def pegs(k):
    n=[3,4,5,5,6][k]
    length=[2,4,7,10,14][k]
    while True:
        end=rng.randrange(n*n)
        pegs={end}
        solution=[]
        for _ in range(length):
            moves=[(i,j,2*j-i) for i in sorted(pegs) for j in neighbors(n,i) if j not in pegs and 2*j-i in neighbors(n,j) and 2*j-i not in pegs]
            if not moves:break
            i,j,t=rng.choice(moves)
            pegs.remove(i)
            pegs.update([j,t])
            solution=[t,i]+solution
        if len(solution)==length*2 and end not in pegs:break
    jumps=[path(n,[i,j]) for i,j in zip(solution[::2],solution[1::2])]
    return board('pegs',['Salto de rana','Canicas de jade','La constelación','Piedras de río','La última estrella'][k],'circle.hexagongrid',
        'Deja una sola ficha en la casilla de la estrella. Toca una ficha y después un hueco a dos pasos, en horizontal o vertical. Debes saltar sobre otra ficha, que se retira.',
        'Piensa en el último salto hacia la estrella. Evita dejar una ficha aislada lejos de las demás.',
        'Prueba estos primeros saltos: '+', '.join(jumps[:max(1,length//3)])+'.',
        'Una solución, con el origen y el destino de cada salto: '+', '.join(jumps)+'.',solution,n,sorted(pegs),[end])

def boards(level):
    functions=([lights,coins,trail,line,jars] if level%2==0 else [ice,pegs,mosaic,queens,code])
    return [f(level//2) for f in functions]
