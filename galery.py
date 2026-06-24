import numpy as np
buildings = np.array([
    ['1', 'Cursor'        , 15    , 0.1  ],
    ['2', 'Grandma'       , 100   , 1    ],
    ['3', 'Farm'          , 1100  , 8    ],
    ['4', 'Mine'          , 12000 , 47   ],
    ['5', 'Factory'       , 13e4  , 260  ],
    ['6', 'Bank'          , 14e5  , 1400 ],
    ['7', 'Temple'        , 2e7   , 7800 ],
    ['8', 'Wizard tower'  , 33e7  , 44000],
    ['9', 'Shipment'      , 51e8  , 26e4 ],
    ['a', 'Alchemy lab'   , 75e9  , 16e5 ],
    ['b', 'Portal'        , 1e10  , 10e6 ],
    ['c', 'Time machine'  , 14e12 , 65e6 ],
    ['d', 'Antimatter.C'  , 17e13 , 43e7 ],
    ['e', 'Prism'         , 21e14 , 90e8 ],
    ['f', 'Chancemaker'   , 2.6e16, 21e9 ], 
    ['g', 'Fractal'       , 3.1e17, 15e10],
    ['h', 'Python console', 3.8e18, 11e11],
    ['i', 'Idleverse'     , 4.6e19, 83e11],
    ['j', 'Cortex baker'  , 5.4e20, 64e12],
    ['k', 'You'           , 6.7e21, 51e13]
], dtype=object)
_ = {
    'Category':{
        'KEY'  : (..., 0),
        'NAME' : (..., 1),
        'PRICE': (..., 2),
        'CPS'  : (..., 3)
    },
    'Building':{
        'Cursor'        :(0 , ...),
        'Grandma'       :(1 , ...),
        'Farm'          :(2 , ...),
        'Mine'          :(3 , ...),
        'Factory'       :(4 , ...),
        'Bank'          :(5 , ...),
        'Temple'        :(6 , ...),
        'Wizard tower'  :(7 , ...),
        'Shipment'      :(8 , ...),
        'Alchemy lab'   :(9 , ...),
        'Portal'        :(10, ...),
        'Time machine'  :(11, ...),
        'Antimatter.C'  :(12, ...),
        'Prism'         :(13, ...),
        'Chancemaker'   :(14, ...),
        'Fractal'       :(15, ...),
        'Python console':(16, ...),
        'Idleverse'     :(17, ...),
        'Cortex baker'  :(18, ...),
        'You'           :(19, ...),
    }
}
requisitos = {
'cps'      : [1,10,1e3,1e4,1e6,1e7,1e9,1e10,1e12,1e13,1e15,1e16,1e18,1e19],
'galletas' : [1,1000,10000,1e5,1e6,1e8,1e12,1e14,1e16,1e18,1e20,1e22,1e24,1e26],
'edificios': [1,50,100,150,200,250,300]*20,
'error'    : [1,100,1000,1e4],
'GC'       : [1,7,77,777]
}

News = [
    "AYUDA!",
    '"Me das asco." -abuela',
    "Es hora de dejar de jugar.",
    "El azucar te hace lento",
    "Se descubre que Dios es una galleta gigante",
    "Tu raton se rompe en pedazos",
    "Horda de ancianas protestan sobre la empresa",
    "14 paises tienen economia basada en la galleta",
    "Tengo hambre",
    "Se advierte que las galletas son demasiados saludables",
    "Cientificos dicen que el universo es una galleta",
    "Un hombre se casa con una galleta",
    "Se abren nuevas fabricas de galletas en la luna",
    "Miawdelicioso",
    "Articulo 03: Sera ilegal profanar cementerios de galletas",
    "***Hola***",
    "Has pensado de lo adictivo que es esto?",
    "Chimpanze aprende a hacer galletas",
    "Nuevas galletas con IA integrada!",
    '"Te adverti." -abuela',
    "Te estoy viendo... - ???",
    "Por mucho que me aprietes no morire"
]

ach_name = [
    [ # CANTIDAD de galletas
    "Empezando",
    "Confiteria llena",
    "Millonario",
    "Sin palabras",
    "Confiteria mundial",
    "Arreglaste el hambre",
    "Confiteria galactica",
    "Confiteria temporal",
    "Galleta tras galleta",
    "Galletas 10D?!",
    "Sigo con hambre",
    "Es hora de parar",
    "Me escuchaste?",
    "PARA"
    ],
    [ # CANTIDAD de CPS
    "Ritmo normal",
    "Manos prodigiosas",
    "Buena empresa",
    "Economia nacional",
    "Economia mundial",
    "Cualquier sabor vale",
    "Armas galletales",
    "Adios hambre mundial",
    "Demasiado rapido",
    "ya no hay mas sabores",
    "Galletas hacen fabricas",
    "Piensa en tu familia",
    "Se necesitan almacenes",
    "Sin sitio en el universo"
    ],
    [ # Galletas doradas tocadas
    "Dia de suerte","Suertudo","Gato blanco..","Trebol de 5 hojas"
    ],
    [ # Errores cometidos
    "Erroneo","No aprendes","Lo haces aproposito?","Problemas mentales"
    ],
    [ # CANTIDAD de cada estructura
        f"{req} of {b_name}" 
        for b_name in buildings[_['Category']['NAME']] 
        for req in [1,50,100,150,200,250,300]
    ]
]

Shortnumbers = {
    3 :"K" , 6 :"M" , 9 :"B" , 12:"T" , 15:"C" ,
    18:"Q" , 21:"S" , 24:"H" , 27:"O" , 30:"N" , 
    33:"D" , 36:"UD", 39:"DD", 42:"TD", 45:"CD",
    48:"QD", 51:"SD", 54:"HD", 57:"OD", 60:"ND"
}

cookietier = [
    [ # Tier 1
    "Cookie crumbs",
    "Plain cookie",
    "Sugar cookie",
    "One lone chip...",
    "Nutella cookie",
    "Half cookie",
    "Outmeal cookie",
    "Salt cookie",
    "Cheese cookie"
    ],
    [ # Tier 2
    "Peanut butter cookie",
    "Coconut cookie", 
    "Macademia nuts cookie", 
    "Almond cookies",
    "Halzenut cookie",
    "Walnut cookie",
    "Cashew cookie",
    "White chocolate cookie",
    "Milk chocolate cookie",
    "Double chip cookie",
    "All-chocolate cookie",
    "Elipse cookie",
    "Zebra cookie"
    ],
    [ # Tier 3
    "Checker cookie",
    "Butter cookie",
    "Cream cookie",
    "Lombardia cookie",
    "Bastenaken cookie"
    ],
    [
    "Cinnamon cookie",
    "Vanity cookie",
    "Pinwheel cookie",
    "Caramel cookie",
    "Candy cookie",
    "Big chip cookie",
    "One-chip cookie",
    "Sprinkles cookie",
    "No-bake cookie",
    "Maple cookie",
    "Persian rice cookie",
    "Norwegian cookie",
    "Ube cookie",
    "Butterscotch cookie",
    "Molasses cookie",
    "Waffle cookie"
    ],
    [ # Tier 4
    "Black chocolate coated",
    "White chocolate coated",
    "Pure black cookie",
    "Pure white cookie",
    "Mini-cookies", 
    "Earl grey cookie",
    "Chay tea cookie",
    "Corn syrup cookie",
    "Icebox cookie",
    "Cornflake cookie",
    "Tofu cookie",
    "No-gluten cookie",
    "Russian bread cookie",
    "Berger cookie",
    "Milk cookie",
    "Meringue cookie",
    "Yogurt cookie",
    "Thumbprint cookie",
    "Granolla cookie",
    "Ricotta cookie",
    "Sesame cookie",
    "Rosette cookie"
    ],
    [ # Tier 5
    "The real cookie",
    "The Big Cookie",
    "Antimatter cookie",
    "Digital cookie",
    "Shampoo cookie?!",
    "Not a cookie",
    "Box without cookies",
    "Meaty cookie",
    "Nuclear cookie"
    ]
]
Pantalla_upgrades = (
"||============================================||\n"
"||     $$   ^^^     UPGRADES     ^^^   $$     ||\n"
"||____________________________________________||\n"
"|||                                          |||\n"
"{}"
"|||__________________________________________|||\n"
"|||==========================================|||\n"
">Compra aprentando caracter, ESPACIO para salir<\n")
Pantalla_sell_buildings = (
"||=========================================||\n"
"||   $$   ^^^  SELL BUILDINGS   ^^^   $$   ||\n"
"||_________________________________________||\n"
"|||                                       |||\n"
"{}"
"|||_______________________________________|||\n"
"|||=======================================|||\n"
">Vende aprentando caracter, ESPACIO para salir<\n")
Pantalla_archivements = (
"||==============================||\n"
"||         ACHIEVEMENTS         ||\n"
"||______________________________||\n"
"|||                            |||\n"
"{}"
"|||____________________________|||\n"
"|||============================|||\n"
"      >ESPACIO para salir<\n")
Pantalla_keyblidings = (
f"||=======================================|=======================================||\n"
f"||    ?'`#=     KEYBLINDINGS     %&$!(   |       And some abreviations...        ||\n"
f"||_______________________________________!_______________________________________||\n"
f"|||                                      :                                      |||\n"
f"|||  I  |  Thats why you're here...      :   K-Thousand  / ctrl+c - QUIT        |||\n"
f"|||  A  |  See achievements              :   M-Million   / UD-Undecillion       |||\n"
f"|||  B  |  Export game code              :   B-Billion   / DD-Duodecillion      |||\n"
f"|||  E  |  Buy buildings                 :  T-Trillion   / TD-Tredecillion      |||\n"
f"|||  S  |  Sell buildings                : C-Quadrillion / CD-Quattordecillion  |||\n"
f"|||  X  |  Put away the cookie monster   : Q-Quintillion / QD-Quindecillion     |||\n"
f"|||  U  |  Get upgrades                  :  S-Sextillion / SD-Sexdecillion      |||\n"
f"|||SPACE|  Get home                      :  H-Septillion / HD-Septendecillion   |||\n"
f"|||  N  |  Change name                   :  O-Octillion  / OD-Octodecillion     |||\n"
f"||| ??? |  GOD mode                      :  N-Nonillion  / ND-Novemdecillion    |||\n"
f"|||  C- |  C & any key,PRESS BIG COOKIE  :  D-Decillion  / V-Vigintillion       |||\n"
f"|||______________________________________:______________________________________|||\n"
f"||===============================================================================||\n"
f"Press anything to go back")
Pantalla_buy_buildings = (
"||=========================================||\n"
"||   $$   ^^^   BUY BUILDINGS   ^^^   $$   ||\n"
"||_________________________________________||\n"
"|||                                       |||\n"
"{}"
"|||_______________________________________|||\n"
"|||=======================================|||\n"
">Compra aprentando caracter, ESPACIO para salir<\n")
Pantalla_exportacion = (
"| | COPY THE EXPORTATION | |\n"
"V V                      V V\n"
" Press any key to continue \n"
"{}")
Pantalla_importacion = (
"||=======================================||\n"
"||  You have a import to get your game?  ||\n"
"||=======================================||\n"
"|||  If theres not import put  COOKIE   |||\n"
"|||  anything to get new game  CLICKER  |||\n"
"|||              V v V v V              |||\n")

Galleta1 = ["   .-oo000oo-.   ","                 "]
Galleta2 = [" .8888888888888. ","     .-ooo-.     "]
Galleta3 = [":88888*88888^888:","   .888888888.   "]
Galleta4 = ["88*88888888888888","   8888*888^88   "]
Galleta5 = ["888888*8888888888","   88888888888   "]
Galleta6 = [":888888888888888:","   '888888888'   "]
Galleta7 = [" '8888888888888' ","     `**o**'     "]
Galleta8 = ["   `**oo0oo**'   ","                 "]
