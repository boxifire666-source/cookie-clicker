import base64
import curses
import json
import random
import time
from datetime import datetime
from math import prod

import numpy as np
from Galery import *


edificios_tier = {0:5, 1:50, 2:500, 3:50000}

class Game:
    def __init__(self):
        self.name = None
        self.cookies = 0
        self.N_tick = 99
        self.GC_clicked = 0
        self.Error_N = 0
        self.click_by_CPS = 5
        self.Multiplicator = 1
        self.AllTime_click = 0
        self.AllTime_cookies = 0
        self.Inicio_partida = datetime.now()

    def calcular_tiempo(self):
        diferencia = datetime.now() - S.Inicio_partida
        dias = int(diferencia.days)
        horas, resto = divmod(diferencia.seconds, 3600)
        minutos, segundos = divmod(resto, 60)
        if minutos == 0 and horas == 0 and dias == 0:
            return f"{segundos} seg"
        elif horas == 0 and dias == 0:
            return f"{minutos} min  {segundos} seg"
        elif dias == 0:
            return f"{horas} hour  {minutos} min"
        else:
            return f"{dias} days"

    def calcular_sugarlumps(self):
        diferencia = datetime.now() - S.Inicio_partida
        return int(diferencia.days)

    def calcular_cps(self, edificios, *extra):
        Produccion_edificio = sum([x.cantidad * x.produccion for x in edificios])
        return (
            Produccion_edificio
            * Effects.multiplicator
            * (1 + S.calcular_sugarlumps() / 100)
            * (prod(extra) + 1)
        )
    @classmethod
    def importar(cls, importado):
        S.__dict__.update(importado)
    @classmethod
    def exportar(cls):
        return {k: v for k, v in vars(S).items() if not callable(v)}

S = Game()  # DATOS CENTRALES::::::::::::::::::::::::::::::::::::::::::::::::::::::

# GC = Golden cookie
class Effects:
    efect = False
    active = np.empty(0, dtype=object)
    multiplicator = 1

    def __init__(self, efecto, duracion, mensaje):
        self.efecto = efecto
        self.duracion = duracion
        self.mensaje = mensaje
        Effects.active = np.append(Effects.active, self)
        mensajes(self.mensaje, 19, self.duracion)

    def __isub__(self, v):
        self.duracion -= v
        return self

    @classmethod
    def revisar(cls):
        if len(cls.active) == 0:
            cls.multiplicator = 1
            return
        cls.multiplicator = math.prod(e.efecto for e in cls.active)
        cls.active[:] -= 1
        cls.active = cls.active[[i.duracion > 0 for i in cls.active]]


class GoldenCookie:
    estado = False
    counter = 0
    now = None

    def __init__(self):
        GoldenCookie.counter = 0
        now = self
        mensajes(
            "Aparecio una galleta dorada!! ESPACIO para recolectar", 19, 60, blink=2
        )

    @classmethod
    def animar(cls, module):
        global Y, X
        d = module.add
        cls.counter += cls.estado
        if (random.random() + cls.estado) < 0.00013 or cls.estado:
            if not cls.estado:
                Y, X = random.randint(8, 16), random.randint(4, 70)
            cls.estado = True
            if cls.counter < 20:
                d(".", Y, X)
            elif cls.counter < 40:
                d("o", Y, X)
            elif cls.counter < 60:
                d("_", Y - 1, X)
                d("( )", Y, X - 1)
                d("*", Y + 1, X)
            elif cls.counter < 80:
                d(".-.", Y - 1, X - 1)
                d("( * )", Y, X - 2)
                d("`-*", Y + 1, X - 1)
            elif cls.counter < 240:
                d(".-=-.", Y - 1, X - 2)
                d("( ' , )", Y, X - 3)
                d("`*-**", Y + 1, X - 2)
            elif cls.counter >= 240:
                cls.estado = False

    @classmethod
    def clicked(cls):
        for i in mensajes.active:
            if i.message == "Aparecio una galleta dorada!! ESPACIO para recolectar":
                mensajes.active.remove(i)
                break
        if cls.estado == True:
            typeGC = random.choice([1, None])
            p = random.random()
            if typeGC == 1:
                if 0 < p < 0.20:
                    Efectos(7, 500, "Multiplicador de CPS x7!")
                elif 0.20 < p < 0.60:
                    Efectos(2, 500, "Multiplicador de CPS x2")
                elif 0.60 < p < 1:
                    Efectos(0.5, 1000, "Coagulo, -50% CPS...")
            else:
                if 0 < p < 0.20:
                    ClaseE[
                        random.randint(
                            0,
                            max(
                                n + 1
                                for n, edi in enumerate(ClaseE)
                                if edi.cantidad > 0
                            )
                            + 1,
                        )
                    ]._comprar()
                elif 0.20 < p < 0.40:
                    S.cookies -= S.cookies * 30 / 100
                elif 0.40 < p < 1:
                    S.cookies += S.cookies * 15 / 100

            S.GC_clicked += 1
            cls.estado = False




class mensajes:
    active = []

    def __init__(self, message, line, duration, blink=None):
        self.duration = duration
        self.line = line
        self.message = message
        self.blink = False if not blink else blink
        mensajes.active.append(self)

    @classmethod
    def show(cls, addstr, borrow):
        for self in cls.active[:]:
            borrow(self.line)
            self.duration -= 1
            if self.duration > 0:
                if self.blink:
                    if int(time.time() * self.blink) % 2 == 0:
                        addstr(self.message, self.line)
                else:
                    addstr(self.message, self.line)
            else:
                mensajes.active.remove(self)


class Monster:
    dibujo = ["(- -)", "(*º*)"]

    @staticmethod
    def spawn():
        if random.random() < 0.5:
            posX = random.choice([1, 34])
            posY = random.randint(7, 17)
        else:
            posX = random.randint(1, 34)
            posY = random.choice([7, 17])
        return (posY, posX)

    def __init__(self):
        self.recorrido = []
        self.time_sleep = random.randint(4000, 6000)
        self._boost = 1.0
        self.estado = False
        self.pos = Monster.spawn()

    def Recorrer(self):
        y, x = self.pos
        if (y, x) == (11, 18):
            self._boost = 0.33
            return (x, y)
        dist_Y = 11 - y
        dist_X = 18 - x
        directions = [
            (y + 1 if dist_Y > 0 else y - 1, x),
            (y, x + 1 if dist_X > 0 else x - 1),
        ]
        self.pos = random.choice(directions)

    def __float__(self):
        return self._boost

    def ir(self, respawn=None):
        if respawn:
            self.time_sleep = random.randint(3000, 4000)
            self.pos = Monster.spawn()
            self.estado = False
            self._boost = 1.0
        elif self.time_sleep == 0 or self.estado:
            self.estado = True
            self.Recorrer()
            return (Monster.dibujo[1], *self.pos)
        else:
            self.time_sleep -= 1
            self._boost = 1.0
            return (Monster.dibujo[0], *self.pos)


wrinkler = Monster()


id_counter = 0
existent_nodes = []

def get_id(node=None):
    global id_counter, existent_nodes
    if node:
        if node not in existent_nodes:
            existent_nodes.append(node)
            globals()[node] = 0
        globals()[node] += 1
        return globals()[node]
    id_counter += 1
    return id_counter


def Short(Numero, modo=2):
    n_str = str(int(Numero))
    l_str = len(n_str)
    for key in sorted(Shortnumbers.keys(), reverse=True):
        if l_str > key:
            punto = l_str - key
            entero = n_str[:punto]
            decimales = n_str[punto : punto + modo]
            return f"{entero}.{decimales} {Shortnumbers[key]}"
    return f"{Numero:.{modo}f}"


class Estructuras:  # ESTRUCTURAS:::::::::::::::::::::::::::::::::::::::::::::::
    dct = {}

    def __init__(self, ID, Edificio, precio, produccion):
        self.Edificio = Edificio
        self.cantidad = 0
        self.precio_base = precio
        self.produccion = produccion
        self.ID = ID
        Estructuras.dct[ID] = self

    @property
    def precio(self):
        return self.precio_base * 1.15**self.cantidad

    @classmethod
    def importar(cls, importado):
        for i, c, p in importado:
            cls.dct[i].produccion = p
            cls.dct[i].cantidad = c

    @classmethod
    def exportar(cls):
        return [
            (obj.ID, obj.cantidad, obj.produccion)
            for obj in cls.dct
            if obj.cantidad > 0
        ]

    def _comprar(self):
        self.cantidad += 1

    def _vender(self):
        self.cantidad -= 1

    @classmethod
    def comprar(cls, key):
        if key in cls.dct:
            building = cls.dct[key]
            if S.cookies >= building.precio:
                S.cookies -= building.precio
                building._comprar()
                return True
            return False
        return

    @classmethod
    def vender(cls, key):
        if key in cls.dct:
            building = cls.dct[key]
            if building.cantidad > 0:
                S.cookies += building.precio / 4
                building._vender()
                return building
            return False
        return


ClaseE = [Estructuras(*i) for i in buildings]


class Mejoras:  # MEJORAS:::::::::::::::::::::::::::::::::::::::::::::::::
    comprados = 0
    dct = {}
    def __init__(self, nombre, precio, func, req, ID=None):
        self.nombre = nombre
        self.estado = True
        self.precio = precio
        self.efecto = func
        
        self.ID = ID if ID else get_id()
        Mejoras.dct[self.ID] = self

    @staticmethod
    def actualizar(cls):
        cls.comprados = sum(1 for i in Mejoras.dct.values() if i.estado)

    @classmethod
    def importar(cls, importado):
        for i in importado:
            cls.dct[i].estado = False
            cls.actualizar()
    @classmethod
    def exportar(cls):
        return [ID for ID, obj in dct.keys() if obj.estado == False]

    def comprar(self, key):
        self.efecto()
        self.estado = False
        if T1 in range(255):
            for clase_alta in [Clase_galletas, [Clase_clicks, Clase_edificios]]:
                for clase_baja in clase_alta:
                    for obj in clase_baja:
                        if chr(T1) in (
                            ListaCAlta := [str(up.ID) for up in clase_baja]
                        ):
                            if (
                                S.cookies
                                >= (
                                    ObjBought := clase_baja[
                                        ListaCAlta.index(chr(T1))
                                    ]
                                ).precio
                                and ObjBought.estado
                            ):
                                S.cookies -= ObjBought.precio
                                ObjBought.comprar()
                                Mejoras.comprados += 1

    @classmethod
    def disponibles(cls):
        return [i for i in cls.dct.values() if i.disponible()]
            
        return 
    def __str__(self):
        body = []
        for n, b in enumerate(ClaseE):
            if b.cantidad > 0:
                for tier in edificios_tier:
                    upgrade = Mejoras.ALL['edificios'][(n * 4) + tier]
                    if upgrade.estado == True:
                        body.append(
                            f"||| {upgrade.ID:<3} | {upgrade.nombre:<23} [{Short(upgrade.precio):<8}] |||\n"
                        )
        for i in range(5):
            if UP_clicks[i].estado == True:
                body.append(
                    f"||| {Clase_clicks[i].ID:<3} | {Clase_clicks[i].nombre:<23} [{Short(Clase_clicks[i].precio):<8}] |||\n"
                )
                

        for i in range(6):
            if any([e.estado for e in UP_cookies[i]]):
                body.extend(
                    [
                        f"||| {a.ID:<3} | {a.nombre:<23} [{Short(a.precio):<8}] |||\n"
                        for a in Clase_galletas[i]
                        if a.estado == True
                    ]
                )
                break



UP_building = []
UP_clicks = []
UP_cookies = []



for n, b in enumerate(ClaseE):
    for tier, v in edificios_tier.items():
        UP_building.append(
            Mejoras(
                str(n) + [" of wood", " of stone", " of iron", " of titanium"][tier],
                b.precio * v,

                (
                lambda:
                    b.__dict__.update({'produccion': S.produccion*2})
                ),
                (
                lambda:
                    (S.AllTime_cookies * 5) > (b.precio*v) and b.cantidad > 0
                )
            )
        )

for i in range(5):
    UP_clicks.append(
        Mejoras(
            f"Mouse tier {i+1}",
            [25000, 25e5, 25e7, 25e9, 25e11][i],

            (
            lambda n=5: 
                S.__dict__.update({'click_by_CPS': S.click_by_CPS+n})
            ),
            (
            lambda:
                (S.AllTime_cookies * 5) > ([25000, 25e5, 25e7, 25e9, 25e11][i])
            )
        )
    )

for n_lst, lst in enumerate(cookietier):
    log2 = 1
    for ck_name in lst:
        UP_cookies.append(
            Mejoras(
                ck_name,
                [100, 5e5, 1e11, 1e13, 1e18, 1e25][n_lst] * log2,

                (
                lambda n=(1 + [1, 2, 3, 4, 5, 10][n_lst] / 100):
                    S.__dict__.update({'Multiplicator': S.Multiplicator*n})
                ),
                (
                lambda:
                     ([100, 5e5, 1e11, 1e13, 1e18, 1e25][n_lst] * log2)
                )
            )
        )
        log2 *= 2

Mejoras.ALL = {
    'building':UP_building,
    'click'   :UP_clicks,
    'cookies' :UP_cookies
}
class Logro:
    conseguidos = 0
    por_id = {}

    def __init__(
        self, nombre, requisito
    ):  # ARCHIVEMENTS:::::::::::::::::::::::::::::::::
        self.nombre = nombre
        self.requisito = requisito
        self.desbloqueado = False
        self.ID = get_id()
        Logro.por_id[self.ID] = self

    @staticmethod
    def actualizar():
        Logro.conseguidos = sum(1 for i in Logro.ALL.values() for a in i if a.desbloqueado)

    @classmethod
    def importar(cls, importado):
        for i in importado:
            cls.por_id[i].desbloqueado = True
        cls.actualizar
    def exportar(cls):
        return [
            ID 
            for ID, obj in Logro.por_id.items()
            if obj.desbloqueado == True
        ]
    def __le__(self, valor):
        if not self.desbloqueado and self.requisito <= valor:
            self.desbloqueado = True
            return True
        return False

    def __str__(self):
        self.estado = "unblocked" if self.desbloqueado else "blocked  "
        return f"{estado} | {self.nombre} (Req: {self.requisito})"

Logro.ALL = {
    'edificios':
        [Logro(i, requisitos["edificios"][n]) for n, i in enumerate(ach_name[4])],
    'error'    :
        [Logro(i, requisitos["error"    ][n]) for n, i in enumerate(ach_name[3])],
    'GC'       :
        [Logro(i, requisitos["GC"       ][n]) for n, i in enumerate(ach_name[2])],
    'cps'      :
        [Logro(i, requisitos["cps"      ][n]) for n, i in enumerate(ach_name[1])],
    'galletas' :
        [Logro(i, requisitos["galletas" ][n]) for n, i in enumerate(ach_name[0])]
}
##########################################################################################
class win:
    def __init__(self, pallete):
        self.stdscr = pallete

    def ear(self, Mensaje, Y=0, X=0):
        self.stdscr.erase()
        self.stdscr.addstr(Y, X, str(Mensaje))
        self.stdscr.refresh()

    def add_refresh(self, Mensaje, Y=0, X=0):
        self.stdscr.addstr(Y, X, str(Mensaje))
        self.stdscr.refresh()

    def clr(self):
        self.stdscr.erase()

    def add(self, Mensaje, Y=0, X=0):
        self.stdscr.addstr(Y, X, str(Mensaje))

    def refresh(self):
        self.stdscr.refresh()

    def lclr(self, Y):
        self.stdscr.move(Y, 0)
        self.stdscr.clrtoeol()

    def ladd(self, Mensaje, Y):
        self.stdscr.move(Y, 0)
        self.stdscr.clrtoeol()
        self.stdscr.addstr(str(Mensaje))

    def ladd_refresh(self, Mensaje, Y):
        self.stdscr.move(Y, 0)
        self.stdscr.clrtoeol()
        self.stdscr.addstr(str(Mensaje))
        self.stdscr.refresh()


importacion = input(Pantalla_importacion)
print("\033[H\033[2J\033[3J", end="")


def main(stdscr):
    global S, id_counter
    draw = win(stdscr)
    PANTALLA = ""
    stdscr.keypad(True)  # CONFIGURACION:::::::::::::::::
    stdscr.nodelay(False)
    curses.use_default_colors()
    curses.curs_set(1)
    curses.echo()
    C_Ani = False  # DEFINICIONES INICIALES:::::::::
    seleccion = 0
    S_saved = __import__("copy").deepcopy(S)
    try:
        K = json.loads(base64.b64decode(importacion).decode("utf-8"))
        del importacion
        ClaseE.importar(K["Buildings"])
        Logro.importar(K["Logros"])
        Mejoras.importar(K["Upgrades"])
        S.importar(K["S"])

    except:
        S = S_saved
    if not S.name:  # Nombre::::::::::::::::::::::::
        draw.add("Di el nombre de tu confiteria: ")
        S.name = stdscr.getstr(19).decode("utf-8").strip() or " >:O"
        stdscr.erase()
    curses.resizeterm(40, 130)
    while True:  # GAME LOOP y configuracion de game loop:::::::::::::
        stdscr.nodelay(True)
        curses.noecho()
        curses.curs_set(0)
        try:
            tecla = stdscr.getch()  # Getch::::::::::::::::
            if tecla == -1:
                stdscr.clrtoeol()
                accion = None
            else:
                accion = chr(tecla).lower()
        except:
            accion = None
        S.N_tick += 1
        if S.N_tick % 100 == 0:
            RNG = random.choice(News)
        CPS = S.calcular_cps(ClaseE, float(wrinkler))
        e_cant = [ClaseE[n_bldg].cantidad
            for n_bldg in range(len(Estructuras.dct))
            for _ in range(7)
        ]    
        for n_lst, lst in enumerate(Logro.ALL.values()):
            for n_ach, ach in enumerate(lst):
                if ach.desbloqueado:
                    continue
                values = [
                    e_cant[n_ach],
                    S.Error_N,
                    S.GC_clicked,
                    CPS,
                    S.cookies
                ]
                if ach <= values[n_lst]:
                    mensajes(f"Achievement unblocked! {ach.nombre}", 21, 100)
                    ach.desbloqueado = True
                    Logro.conseguidos += 1
        Logro.actualizar()
        S.cookies += CPS / 20
        S.AllTime_cookies += CPS / 20
        Click = CPS / 100 * S.click_by_CPS + 1
        PrincipalBuildings = (
            lambda x: f"{(CESL:=ClaseE[(seleccion + x) % len(ClaseE)]).ID} | {CESL.Edificio:<16}[ {Short(int(CESL.precio)):<8} ] {CESL.cantidad:<4}"
        )
        PANTALLA = (
            f"______________________________________________________________________________________________________________________________\n"
            f"|                                      |                                                                 |                  |\n"
            f"| {'La confiteria de ' + S.name:^36} |  NEWS: {RNG:^55}  |  SUGAR LUMPS: {S.calcular_sugarlumps():<2} |\n"
            f"|______________________________________|_________________________________________________________________|__________________|\n"
            f"||                                    ||                                           |========================================|\n"
            f"||   {Short(int(S.cookies),0) + '  COOKIES':^30}   ||                  STATS                    |  [Buy/Sell]  |  1  |  10  |  100  |   !|\n"
            f"||   {'per second: '+ Short(CPS,1):^31}  || Total cookies: {Short(S.AllTime_cookies,0):<25}  |_______________________________________!|\n"
            f"||                                    || Cookies in bank: {Short(int(S.cookies),0):<19}      |                                       !|\n"
            f"||          {Galleta1[C_Ani]}         || CPS: {Short(CPS,1):<18}                   | {PrincipalBuildings(0)} !|\n"
            f"||          {Galleta2[C_Ani]}         || Time played: {S.calcular_tiempo():<21}        | {PrincipalBuildings(1)} !|\n"
            f"||          {Galleta3[C_Ani]}         || Cookies per click: {Short(Click,0):<20}   | {PrincipalBuildings(2)} !|\n"
            f"||          {Galleta4[C_Ani]}         || Hand-made cookies: {Short(S.AllTime_click,0):<20}   | {PrincipalBuildings(3)} !|\n"
            f"||          {Galleta5[C_Ani]}         || Golden cookie clicks: {S.GC_clicked:<9}           | {PrincipalBuildings(4)} !|\n"
            f"||          {Galleta6[C_Ani]}         || Total achievements: {Logro.conseguidos:<16}      | {PrincipalBuildings(5)} !|\n"
            f"||          {Galleta7[C_Ani]}         || Upgrades bought: {Mejoras.comprados:<15}          | {PrincipalBuildings(6)} !|\n"
            f"||          {Galleta8[C_Ani]}         || Total of errors?...: {S.Error_N:<13}        | {PrincipalBuildings(7)} !|\n"
            f"||                                    ||___________________________________________| {PrincipalBuildings(8)} !|\n"
            f"||____________________________________||     <=PRESS I for open keyblidings=>      | {PrincipalBuildings(9)} !|\n"
            f"|_v. beta PYTHON_______________________|___________________________________________|_______________________________________!|"
        )
        draw.add(PANTALLA)
        GoldenCookie.animar(draw)
        # ACCIONES:::::::::::::::::::::
        if accion == "x":
            if wrinkler.estado:
                wrinkler.ir(respawn=True)
                boost = 1.0
        elif accion == "c":
            C_Ani = True
        elif accion == "u":  # MEJORAS::::::::::::::
            stdscr.nodelay(False)
            Upgrades_body = []
            while True:



                draw.ear(
                    Pantalla_upgrades.format(
                        "".join(Upgrades_body[seleccion : seleccion + 10])
                    )
                )

                T1 = stdscr.getstr()



                if T1 == curses.KEY_UP:
                    seleccion = (seleccion - 1) % len(Upgrades_body)
                elif T1 == curses.KEY_DOWN:
                    seleccion = (seleccion + 1) % len(Upgrades_body)
                else:
                    break
        elif accion == "b":
            stdscr.nodelay(False)  # COMPRAR EDIFICIOS::::::::::::::::
            while True:

                draw.ear(
                    Pantalla_buy_buildings.format(
                        "".join(
                            [
                                "||| " + PrincipalBuildings(i) + " |||\n"
                                for i in range(10)
                            ]
                        )
                    )
                )

                T1 = stdscr.getch()
                if T1 == curses.KEY_UP:
                    seleccion = (seleccion - 1) % len(ClaseE)
                    continue
                elif T1 == curses.KEY_DOWN:
                    seleccion = (seleccion + 1) % len(ClaseE)
                    continue
                elif T1 == 32:
                    break
                if bought := Estructuras.comprar(chr(T1)):
                    continue
                elif bought == False:
                    S.Error_N += 1
                    mensajes("[!] No tienes dinero!", 20, 60)
                else:
                    S.Error_N += 1
                    mensajes("[!] Este edificio aun no existe!", 20, 60)
                break
        elif accion == "s":
            stdscr.nodelay(False)  # VENDER EDIFICIOS::::::::::::::::::::
            while True:

                draw.ear(
                    Pantalla_sell_buildings.format(
                        "".join(
                            [f"||| {PrincipalBuildings(i)} |||\n" for i in range(10)]
                        )
                    )
                )

                T1 = stdscr.getch()
                if T1 == curses.KEY_UP:
                    seleccion = (seleccion - 1) % len(ClaseE)
                    continue
                elif T1 == curses.KEY_DOWN:
                    seleccion = (seleccion + 1) % len(ClaseE)
                    continue
                elif T1 == 32:
                    break
                if sold := Estructuras.vender(chr(T1)):
                    continue
                elif sold == False:
                    S.Error_N += 1
                    mensajes(
                        f"[!] No tienes elementos de este edificio {Estructuras.dct[chr(T1)].Edificio!r}",
                        20,
                        60,
                    )
                else:
                    S.Error_N += 1
                    mensajes("[!] Este edificio aun no existe!", 20, 60)
                break
        elif accion == "a":  # MEJORAS::::::::::::::
            stdscr.nodelay(False)
            Upgrades_body = []
            id_counter = -1
            while True:
                Achievements_body = [
                    f"||| {get_id():<4} | {i.nombre:<19} |||\n"
                    for a in Logro.ALL
                    for i in a
                    if i.desbloqueado == True
                ]

                draw.ear(
                    Pantalla_archivements.format(
                        "".join(Achievements_body[seleccion : seleccion + 10])
                    )
                )

                T1 = stdscr.getch()
                if T1 == curses.KEY_UP:
                    seleccion = (seleccion - 1) % len(Achievements_body)
                elif T1 == curses.KEY_DOWN:
                    seleccion = (seleccion + 1) % len(Achievements_body)
                else:
                    break
        elif accion == "n":  # CAMBIAR NOMBRE::::::::::::::::::::..
            stdscr.nodelay(False)
            curses.echo()
            curses.curs_set(1)
            draw.ear("El nuevo nombre de la confiteria: ")
            S.name = stdscr.getstr(20).decode("utf-8").strip() or " >:("
        elif accion == "i":  # INFORMACION:::::::::::::::
            stdscr.nodelay(False)
            draw.ear(PANTALLA)
            stdscr.getch()
        elif accion == "e":  # EXPORTACION
            stdscr.nodelay(False)
            exportacion = {
                "S": S.exportar(),
                "Buildings": Estructuras.exportar(),
                "Upgrades": Mejoras.exportar(),
                "Logros": Logro.exportar()
            }
            codigo = base64.b64encode(json.dumps(exportacion).encode("utf-8")).decode(
                "utf-8"
            )

            draw.ear(
                Pantalla_exportacion.format(
                    "\n".join([codigo[i : i + 120] for i in range(0, len(codigo), 120)])
                )
            )

            stdscr.getch()
        elif accion == "":
            pass
        elif tecla == curses.KEY_UP:
            seleccion = (seleccion - 1) % len(ClaseE)
        elif tecla == curses.KEY_DOWN:
            seleccion = (seleccion + 1) % len(ClaseE)
        else:
            if C_Ani == True:
                S.cookies += Click
                S.AllTime_click += Click
                S.AllTime_cookies += Click
                C_Ani = False
            if accion == " ":
                GoldenCookie.estado = False
                GoldenCookie.clicked()
                draw.lclr(19)
        mensajes.show(draw.ladd, draw.lclr)
        draw.add(*wrinkler.ir())
        draw.refresh()
        curses.napms(50)

try:
    if __name__ == "__main__":
        curses.wrapper(main)
except KeyboardInterrupt:
    exportacion = { 
        "S": S.exportar(),
        "Buildings": Estructuras.exportar(),
        "Upgrades": Mejoras.exportar(),
        "Logros": Logro.exportar()
    }
    EXPORTACION = (
        f"| | COPY THE EXPORTATION | |\n"
        f"V V                      V V\n"
        f"{base64.b64encode(json.dumps(exportacion).encode('utf-8')).decode('utf-8')}"
    )
    print(EXPORTACION)