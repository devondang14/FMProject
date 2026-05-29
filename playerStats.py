# playerStats.py
# Player data

PREMIER_LEAGUE_TEAMS = {

    "Arsenal": {
        "formation": "4-3-3",
        "players": [
            {"name": "David Raya",            "position": "GK",  "overall": 86, "pace": 52, "shooting": 15, "passing": 64, "dribbling": 53, "defending": 16, "physical": 77, "gk_diving": 87, "gk_handling": 85, "gk_kicking": 83, "gk_positioning": 86, "gk_reflexes": 88},
            {"name": "Ben White",             "position": "RB",  "overall": 83, "pace": 76, "shooting": 55, "passing": 74, "dribbling": 75, "defending": 80, "physical": 72},
            {"name": "William Saliba",        "position": "CB",  "overall": 87, "pace": 78, "shooting": 42, "passing": 73, "dribbling": 68, "defending": 88, "physical": 84},
            {"name": "Gabriel",               "position": "CB",  "overall": 88, "pace": 68, "shooting": 50, "passing": 70, "dribbling": 63, "defending": 89, "physical": 88},
            {"name": "Jurrien Timber",        "position": "LB",  "overall": 83, "pace": 82, "shooting": 55, "passing": 76, "dribbling": 80, "defending": 81, "physical": 73},
            {"name": "Thomas Partey",         "position": "CM",  "overall": 82, "pace": 70, "shooting": 68, "passing": 78, "dribbling": 76, "defending": 82, "physical": 84},
            {"name": "Martin Odegaard",       "position": "CAM", "overall": 88, "pace": 77, "shooting": 81, "passing": 90, "dribbling": 88, "defending": 62, "physical": 68},
            {"name": "Declan Rice",           "position": "CDM", "overall": 87, "pace": 74, "shooting": 70, "passing": 82, "dribbling": 78, "defending": 87, "physical": 85},
            {"name": "Bukayo Saka",           "position": "RW",  "overall": 88, "pace": 88, "shooting": 82, "passing": 85, "dribbling": 88, "defending": 63, "physical": 72},
            {"name": "Leandro Trossard",      "position": "LW",  "overall": 82, "pace": 80, "shooting": 80, "passing": 78, "dribbling": 82, "defending": 48, "physical": 68},
            {"name": "Kai Havertz",           "position": "ST",  "overall": 83, "pace": 78, "shooting": 81, "passing": 78, "dribbling": 80, "defending": 55, "physical": 79},
        ]
    },

    "Aston Villa": {
        "formation": "4-2-3-1",
        "players": [
            {"name": "Emiliano Martinez",     "position": "GK",  "overall": 87, "pace": 48, "shooting": 20, "passing": 68, "dribbling": 55, "defending": 20, "physical": 84, "gk_diving": 89, "gk_handling": 90, "gk_kicking": 79, "gk_positioning": 91, "gk_reflexes": 89},
            {"name": "Matty Cash",            "position": "RB",  "overall": 78, "pace": 80, "shooting": 58, "passing": 70, "dribbling": 73, "defending": 76, "physical": 74},
            {"name": "Diego Carlos",          "position": "CB",  "overall": 79, "pace": 68, "shooting": 35, "passing": 62, "dribbling": 58, "defending": 82, "physical": 85},
            {"name": "Pau Torres",            "position": "CB",  "overall": 83, "pace": 72, "shooting": 40, "passing": 75, "dribbling": 70, "defending": 84, "physical": 79},
            {"name": "Lucas Digne",           "position": "LB",  "overall": 79, "pace": 74, "shooting": 60, "passing": 78, "dribbling": 74, "defending": 76, "physical": 70},
            {"name": "Youri Tielemans",       "position": "CM",  "overall": 81, "pace": 68, "shooting": 76, "passing": 83, "dribbling": 80, "defending": 72, "physical": 72},
            {"name": "Boubacar Kamara",       "position": "CDM", "overall": 80, "pace": 72, "shooting": 55, "passing": 74, "dribbling": 74, "defending": 81, "physical": 80},
            {"name": "Tijjani Reijnders",     "position": "CAM", "overall": 86, "pace": 80, "shooting": 79, "passing": 84, "dribbling": 85, "defending": 68, "physical": 75},
            {"name": "Leon Bailey",           "position": "RW",  "overall": 81, "pace": 90, "shooting": 76, "passing": 74, "dribbling": 84, "defending": 38, "physical": 64},
            {"name": "Morgan Rogers",         "position": "LW",  "overall": 80, "pace": 84, "shooting": 74, "passing": 75, "dribbling": 82, "defending": 40, "physical": 68},
            {"name": "Ollie Watkins",         "position": "ST",  "overall": 86, "pace": 90, "shooting": 84, "passing": 74, "dribbling": 81, "defending": 45, "physical": 78},
        ]
    },

    "Chelsea": {
        "formation": "4-2-3-1",
        "players": [
            {"name": "Robert Sanchez",        "position": "GK",  "overall": 80, "pace": 50, "shooting": 12, "passing": 62, "dribbling": 48, "defending": 14, "physical": 81, "gk_diving": 82, "gk_handling": 80, "gk_kicking": 78, "gk_positioning": 81, "gk_reflexes": 83},
            {"name": "Reece James",           "position": "RB",  "overall": 84, "pace": 80, "shooting": 70, "passing": 78, "dribbling": 78, "defending": 83, "physical": 79},
            {"name": "Levi Colwill",          "position": "CB",  "overall": 82, "pace": 76, "shooting": 38, "passing": 72, "dribbling": 68, "defending": 83, "physical": 80},
            {"name": "Tosin Adarabioyo",      "position": "CB",  "overall": 78, "pace": 74, "shooting": 35, "passing": 66, "dribbling": 60, "defending": 80, "physical": 79},
            {"name": "Marc Cucurella",        "position": "LB",  "overall": 80, "pace": 78, "shooting": 52, "passing": 74, "dribbling": 76, "defending": 79, "physical": 68},
            {"name": "Moises Caicedo",        "position": "CDM", "overall": 85, "pace": 74, "shooting": 64, "passing": 80, "dribbling": 78, "defending": 85, "physical": 82},
            {"name": "Enzo Fernandez",        "position": "CM",  "overall": 84, "pace": 72, "shooting": 76, "passing": 85, "dribbling": 82, "defending": 74, "physical": 74},
            {"name": "Cole Palmer",           "position": "CAM", "overall": 87, "pace": 76, "shooting": 85, "passing": 85, "dribbling": 88, "defending": 42, "physical": 66},
            {"name": "Pedro Neto",            "position": "LW",  "overall": 82, "pace": 91, "shooting": 74, "passing": 78, "dribbling": 85, "defending": 40, "physical": 62},
            {"name": "Noni Madueke",          "position": "RW",  "overall": 80, "pace": 86, "shooting": 76, "passing": 72, "dribbling": 83, "defending": 36, "physical": 64},
            {"name": "Nicolas Jackson",       "position": "ST",  "overall": 82, "pace": 88, "shooting": 80, "passing": 68, "dribbling": 80, "defending": 38, "physical": 76},
        ]
    },

    "Liverpool": {
        "formation": "4-3-3",
        "players": [
            {"name": "Alisson",               "position": "GK",  "overall": 90, "pace": 52, "shooting": 18, "passing": 74, "dribbling": 60, "defending": 20, "physical": 82, "gk_diving": 90, "gk_handling": 88, "gk_kicking": 85, "gk_positioning": 91, "gk_reflexes": 92},
            {"name": "Trent Alexander-Arnold","position": "RB",  "overall": 87, "pace": 79, "shooting": 72, "passing": 92, "dribbling": 80, "defending": 75, "physical": 68},
            {"name": "Virgil van Dijk",       "position": "CB",  "overall": 89, "pace": 78, "shooting": 60, "passing": 80, "dribbling": 72, "defending": 91, "physical": 90},
            {"name": "Ibrahima Konate",       "position": "CB",  "overall": 85, "pace": 85, "shooting": 42, "passing": 70, "dribbling": 65, "defending": 85, "physical": 88},
            {"name": "Andrew Robertson",      "position": "LB",  "overall": 85, "pace": 84, "shooting": 62, "passing": 84, "dribbling": 78, "defending": 82, "physical": 76},
            {"name": "Alexis Mac Allister",   "position": "CM",  "overall": 85, "pace": 72, "shooting": 76, "passing": 84, "dribbling": 82, "defending": 76, "physical": 74},
            {"name": "Ryan Gravenberch",      "position": "CM",  "overall": 84, "pace": 75, "shooting": 68, "passing": 80, "dribbling": 80, "defending": 74, "physical": 82},
            {"name": "Dominik Szoboszlai",    "position": "CAM", "overall": 84, "pace": 80, "shooting": 80, "passing": 83, "dribbling": 84, "defending": 60, "physical": 78},
            {"name": "Mohamed Salah",         "position": "RW",  "overall": 92, "pace": 89, "shooting": 89, "passing": 84, "dribbling": 90, "defending": 50, "physical": 78},
            {"name": "Alexander Isak",        "position": "ST",  "overall": 88, "pace": 91, "shooting": 86, "passing": 76, "dribbling": 86, "defending": 42, "physical": 76},
            {"name": "Luis Diaz",             "position": "LW",  "overall": 85, "pace": 90, "shooting": 79, "passing": 76, "dribbling": 87, "defending": 45, "physical": 72},
        ]
    },

    "Manchester City": {
        "formation": "4-3-3",
        "players": [
            {"name": "Ederson",               "position": "GK",  "overall": 88, "pace": 55, "shooting": 22, "passing": 78, "dribbling": 62, "defending": 22, "physical": 80, "gk_diving": 86, "gk_handling": 85, "gk_kicking": 92, "gk_positioning": 87, "gk_reflexes": 86},
            {"name": "Kyle Walker",           "position": "RB",  "overall": 82, "pace": 90, "shooting": 60, "passing": 74, "dribbling": 76, "defending": 80, "physical": 76},
            {"name": "Ruben Dias",            "position": "CB",  "overall": 86, "pace": 72, "shooting": 42, "passing": 76, "dribbling": 68, "defending": 88, "physical": 85},
            {"name": "Manuel Akanji",         "position": "CB",  "overall": 84, "pace": 80, "shooting": 40, "passing": 72, "dribbling": 66, "defending": 85, "physical": 82},
            {"name": "Josko Gvardiol",        "position": "LB",  "overall": 85, "pace": 82, "shooting": 55, "passing": 76, "dribbling": 78, "defending": 85, "physical": 82},
            {"name": "Rodri",                 "position": "CDM", "overall": 90, "pace": 66, "shooting": 72, "passing": 89, "dribbling": 82, "defending": 90, "physical": 84},
            {"name": "Kevin De Bruyne",       "position": "CM",  "overall": 90, "pace": 74, "shooting": 84, "passing": 94, "dribbling": 88, "defending": 64, "physical": 76},
            {"name": "Bernardo Silva",        "position": "CM",  "overall": 87, "pace": 78, "shooting": 78, "passing": 87, "dribbling": 88, "defending": 68, "physical": 70},
            {"name": "Phil Foden",            "position": "LW",  "overall": 88, "pace": 82, "shooting": 84, "passing": 84, "dribbling": 88, "defending": 44, "physical": 68},
            {"name": "Erling Haaland",        "position": "ST",  "overall": 90, "pace": 89, "shooting": 94, "passing": 66, "dribbling": 80, "defending": 44, "physical": 88},
            {"name": "Jeremy Doku",           "position": "RW",  "overall": 83, "pace": 96, "shooting": 74, "passing": 74, "dribbling": 88, "defending": 36, "physical": 62},
        ]
    },

    "Manchester United": {
        "formation": "3-5-2",
        "players": [
            {"name": "Andre Onana",           "position": "GK",  "overall": 83, "pace": 52, "shooting": 14, "passing": 70, "dribbling": 54, "defending": 16, "physical": 80, "gk_diving": 84, "gk_handling": 82, "gk_kicking": 85, "gk_positioning": 83, "gk_reflexes": 84},
            {"name": "Lisandro Martinez",     "position": "CB",  "overall": 83, "pace": 72, "shooting": 40, "passing": 72, "dribbling": 68, "defending": 85, "physical": 82},
            {"name": "Harry Maguire",         "position": "CB",  "overall": 78, "pace": 58, "shooting": 38, "passing": 66, "dribbling": 56, "defending": 80, "physical": 84},
            {"name": "Victor Lindelof",       "position": "CB",  "overall": 78, "pace": 68, "shooting": 32, "passing": 68, "dribbling": 60, "defending": 79, "physical": 76},
            {"name": "Noussair Mazraoui",     "position": "RB",  "overall": 81, "pace": 78, "shooting": 55, "passing": 72, "dribbling": 76, "defending": 79, "physical": 74},
            {"name": "Diogo Dalot",           "position": "LB",  "overall": 80, "pace": 82, "shooting": 58, "passing": 72, "dribbling": 76, "defending": 77, "physical": 72},
            {"name": "Bruno Fernandes",       "position": "CAM", "overall": 87, "pace": 76, "shooting": 82, "passing": 88, "dribbling": 85, "defending": 62, "physical": 72},
            {"name": "Casemiro",              "position": "CDM", "overall": 83, "pace": 60, "shooting": 66, "passing": 80, "dribbling": 72, "defending": 86, "physical": 86},
            {"name": "Bryan Mbeumo",          "position": "RW",  "overall": 85, "pace": 84, "shooting": 80, "passing": 76, "dribbling": 84, "defending": 44, "physical": 72},
            {"name": "Matheus Cunha",         "position": "LW",  "overall": 83, "pace": 82, "shooting": 78, "passing": 74, "dribbling": 85, "defending": 40, "physical": 70},
            {"name": "Rasmus Hojlund",        "position": "ST",  "overall": 81, "pace": 87, "shooting": 80, "passing": 66, "dribbling": 78, "defending": 40, "physical": 80},
        ]
    },

    "Newcastle United": {
        "formation": "4-3-3",
        "players": [
            {"name": "Nick Pope",             "position": "GK",  "overall": 84, "pace": 50, "shooting": 14, "passing": 62, "dribbling": 48, "defending": 16, "physical": 80, "gk_diving": 85, "gk_handling": 84, "gk_kicking": 76, "gk_positioning": 86, "gk_reflexes": 85},
            {"name": "Kieran Trippier",       "position": "RB",  "overall": 83, "pace": 72, "shooting": 68, "passing": 84, "dribbling": 72, "defending": 78, "physical": 70},
            {"name": "Fabian Schar",          "position": "CB",  "overall": 81, "pace": 68, "shooting": 52, "passing": 72, "dribbling": 62, "defending": 82, "physical": 78},
            {"name": "Sven Botman",           "position": "CB",  "overall": 81, "pace": 70, "shooting": 36, "passing": 66, "dribbling": 60, "defending": 83, "physical": 82},
            {"name": "Lewis Hall",            "position": "LB",  "overall": 77, "pace": 78, "shooting": 50, "passing": 70, "dribbling": 72, "defending": 74, "physical": 68},
            {"name": "Sandro Tonali",         "position": "CM",  "overall": 86, "pace": 72, "shooting": 74, "passing": 84, "dribbling": 84, "defending": 80, "physical": 78},
            {"name": "Bruno Guimaraes",       "position": "CM",  "overall": 86, "pace": 74, "shooting": 76, "passing": 86, "dribbling": 85, "defending": 78, "physical": 80},
            {"name": "Joelinton",             "position": "CM",  "overall": 82, "pace": 78, "shooting": 72, "passing": 74, "dribbling": 80, "defending": 76, "physical": 88},
            {"name": "Anthony Gordon",        "position": "LW",  "overall": 83, "pace": 91, "shooting": 76, "passing": 74, "dribbling": 84, "defending": 44, "physical": 68},
            {"name": "Harvey Barnes",         "position": "RW",  "overall": 80, "pace": 88, "shooting": 74, "passing": 70, "dribbling": 80, "defending": 38, "physical": 68},
            {"name": "Callum Wilson",         "position": "ST",  "overall": 79, "pace": 84, "shooting": 80, "passing": 64, "dribbling": 74, "defending": 36, "physical": 76},
        ]
    },

    "Tottenham Hotspur": {
        "formation": "4-2-3-1",
        "players": [
            {"name": "Guglielmo Vicario",     "position": "GK",  "overall": 83, "pace": 52, "shooting": 14, "passing": 66, "dribbling": 52, "defending": 16, "physical": 78, "gk_diving": 84, "gk_handling": 83, "gk_kicking": 82, "gk_positioning": 85, "gk_reflexes": 86},
            {"name": "Pedro Porro",           "position": "RB",  "overall": 81, "pace": 84, "shooting": 62, "passing": 74, "dribbling": 78, "defending": 76, "physical": 72},
            {"name": "Cristian Romero",       "position": "CB",  "overall": 85, "pace": 78, "shooting": 42, "passing": 70, "dribbling": 66, "defending": 87, "physical": 82},
            {"name": "Micky van de Ven",      "position": "CB",  "overall": 84, "pace": 91, "shooting": 38, "passing": 72, "dribbling": 68, "defending": 84, "physical": 80},
            {"name": "Destiny Udogie",        "position": "LB",  "overall": 81, "pace": 86, "shooting": 56, "passing": 72, "dribbling": 76, "defending": 78, "physical": 74},
            {"name": "Yves Bissouma",         "position": "CDM", "overall": 80, "pace": 70, "shooting": 60, "passing": 76, "dribbling": 76, "defending": 80, "physical": 82},
            {"name": "Pape Sarr",             "position": "CM",  "overall": 79, "pace": 80, "shooting": 66, "passing": 74, "dribbling": 78, "defending": 68, "physical": 76},
            {"name": "James Maddison",        "position": "CAM", "overall": 83, "pace": 72, "shooting": 78, "passing": 84, "dribbling": 82, "defending": 50, "physical": 66},
            {"name": "Brennan Johnson",       "position": "RW",  "overall": 80, "pace": 90, "shooting": 74, "passing": 68, "dribbling": 80, "defending": 38, "physical": 66},
            {"name": "Dejan Kulusevski",      "position": "LW",  "overall": 82, "pace": 80, "shooting": 76, "passing": 78, "dribbling": 82, "defending": 44, "physical": 72},
            {"name": "Dominic Solanke",       "position": "ST",  "overall": 80, "pace": 78, "shooting": 78, "passing": 68, "dribbling": 74, "defending": 42, "physical": 80},
        ]
    },

    "Brighton": {
        "formation": "4-2-3-1",
        "players": [
            {"name": "Bart Verbruggen",       "position": "GK",  "overall": 80, "pace": 52, "shooting": 12, "passing": 64, "dribbling": 50, "defending": 14, "physical": 78, "gk_diving": 81, "gk_handling": 80, "gk_kicking": 78, "gk_positioning": 80, "gk_reflexes": 82},
            {"name": "Joel Veltman",          "position": "RB",  "overall": 76, "pace": 72, "shooting": 52, "passing": 70, "dribbling": 68, "defending": 76, "physical": 70},
            {"name": "Lewis Dunk",            "position": "CB",  "overall": 80, "pace": 64, "shooting": 42, "passing": 70, "dribbling": 60, "defending": 82, "physical": 82},
            {"name": "Jan Paul van Hecke",    "position": "CB",  "overall": 79, "pace": 72, "shooting": 38, "passing": 68, "dribbling": 62, "defending": 81, "physical": 78},
            {"name": "Pervis Estupinan",      "position": "LB",  "overall": 80, "pace": 86, "shooting": 58, "passing": 74, "dribbling": 76, "defending": 76, "physical": 70},
            {"name": "Carlos Baleba",         "position": "CDM", "overall": 78, "pace": 72, "shooting": 58, "passing": 74, "dribbling": 76, "defending": 78, "physical": 78},
            {"name": "Billy Gilmour",         "position": "CM",  "overall": 77, "pace": 68, "shooting": 60, "passing": 80, "dribbling": 78, "defending": 72, "physical": 66},
            {"name": "Georginio Rutter",      "position": "CAM", "overall": 78, "pace": 80, "shooting": 72, "passing": 74, "dribbling": 80, "defending": 44, "physical": 68},
            {"name": "Kaoru Mitoma",          "position": "LW",  "overall": 82, "pace": 88, "shooting": 74, "passing": 74, "dribbling": 86, "defending": 44, "physical": 66},
            {"name": "Simon Adingra",         "position": "RW",  "overall": 78, "pace": 87, "shooting": 70, "passing": 68, "dribbling": 80, "defending": 38, "physical": 62},
            {"name": "Joao Pedro",            "position": "ST",  "overall": 80, "pace": 78, "shooting": 78, "passing": 70, "dribbling": 80, "defending": 38, "physical": 74},
        ]
    },

    "West Ham": {
        "formation": "4-2-3-1",
        "players": [
            {"name": "Alphonse Areola",       "position": "GK",  "overall": 79, "pace": 48, "shooting": 10, "passing": 60, "dribbling": 46, "defending": 12, "physical": 80, "gk_diving": 80, "gk_handling": 79, "gk_kicking": 74, "gk_positioning": 80, "gk_reflexes": 81},
            {"name": "Vladimir Coufal",       "position": "RB",  "overall": 77, "pace": 78, "shooting": 55, "passing": 68, "dribbling": 70, "defending": 75, "physical": 72},
            {"name": "Kurt Zouma",            "position": "CB",  "overall": 78, "pace": 72, "shooting": 38, "passing": 62, "dribbling": 58, "defending": 81, "physical": 85},
            {"name": "Konstantinos Mavropanos","position": "CB", "overall": 77, "pace": 68, "shooting": 35, "passing": 60, "dribbling": 55, "defending": 79, "physical": 82},
            {"name": "Emerson Palmieri",      "position": "LB",  "overall": 77, "pace": 76, "shooting": 52, "passing": 70, "dribbling": 72, "defending": 74, "physical": 68},
            {"name": "Edson Alvarez",         "position": "CDM", "overall": 81, "pace": 68, "shooting": 58, "passing": 74, "dribbling": 72, "defending": 82, "physical": 82},
            {"name": "Lucas Paqueta",         "position": "CM",  "overall": 83, "pace": 74, "shooting": 74, "passing": 82, "dribbling": 85, "defending": 62, "physical": 72},
            {"name": "Jarrod Bowen",          "position": "RW",  "overall": 82, "pace": 85, "shooting": 78, "passing": 74, "dribbling": 80, "defending": 50, "physical": 70},
            {"name": "Mohammed Kudus",        "position": "CAM", "overall": 82, "pace": 84, "shooting": 76, "passing": 74, "dribbling": 85, "defending": 46, "physical": 70},
            {"name": "Crysencio Summerville", "position": "LW",  "overall": 80, "pace": 90, "shooting": 72, "passing": 68, "dribbling": 82, "defending": 38, "physical": 62},
            {"name": "Niclas Fullkrug",       "position": "ST",  "overall": 80, "pace": 60, "shooting": 83, "passing": 68, "dribbling": 68, "defending": 38, "physical": 86},
        ]
    },

    "Fulham": {
        "formation": "4-2-3-1",
        "players": [
            {"name": "Bernd Leno",            "position": "GK",  "overall": 82, "pace": 50, "shooting": 12, "passing": 64, "dribbling": 50, "defending": 14, "physical": 78, "gk_diving": 83, "gk_handling": 82, "gk_kicking": 78, "gk_positioning": 84, "gk_reflexes": 83},
            {"name": "Kenny Tete",            "position": "RB",  "overall": 77, "pace": 82, "shooting": 54, "passing": 70, "dribbling": 74, "defending": 74, "physical": 70},
            {"name": "Calvin Bassey",         "position": "CB",  "overall": 78, "pace": 76, "shooting": 35, "passing": 64, "dribbling": 60, "defending": 80, "physical": 82},
            {"name": "Tosin Adarabioyo",      "position": "CB",  "overall": 78, "pace": 74, "shooting": 35, "passing": 66, "dribbling": 60, "defending": 80, "physical": 79},
            {"name": "Antonee Robinson",      "position": "LB",  "overall": 80, "pace": 88, "shooting": 56, "passing": 72, "dribbling": 76, "defending": 76, "physical": 70},
            {"name": "Harrison Reed",         "position": "CDM", "overall": 76, "pace": 66, "shooting": 56, "passing": 76, "dribbling": 72, "defending": 76, "physical": 72},
            {"name": "Andreas Pereira",       "position": "CM",  "overall": 78, "pace": 74, "shooting": 72, "passing": 78, "dribbling": 78, "defending": 56, "physical": 68},
            {"name": "Tom Cairney",           "position": "CAM", "overall": 77, "pace": 66, "shooting": 70, "passing": 80, "dribbling": 76, "defending": 52, "physical": 68},
            {"name": "Harry Wilson",          "position": "RW",  "overall": 77, "pace": 74, "shooting": 74, "passing": 74, "dribbling": 78, "defending": 40, "physical": 62},
            {"name": "Adama Traore",          "position": "LW",  "overall": 78, "pace": 96, "shooting": 66, "passing": 64, "dribbling": 82, "defending": 36, "physical": 80},
            {"name": "Raul Jimenez",          "position": "ST",  "overall": 79, "pace": 74, "shooting": 80, "passing": 68, "dribbling": 74, "defending": 38, "physical": 76},
        ]
    },

    "Nottingham Forest": {
        "formation": "4-2-3-1",
        "players": [
            {"name": "Matz Sels",             "position": "GK",  "overall": 79, "pace": 50, "shooting": 12, "passing": 62, "dribbling": 48, "defending": 14, "physical": 78, "gk_diving": 80, "gk_handling": 79, "gk_kicking": 76, "gk_positioning": 80, "gk_reflexes": 81},
            {"name": "Neco Williams",         "position": "RB",  "overall": 77, "pace": 84, "shooting": 54, "passing": 68, "dribbling": 72, "defending": 74, "physical": 68},
            {"name": "Murillo",               "position": "CB",  "overall": 80, "pace": 80, "shooting": 36, "passing": 66, "dribbling": 62, "defending": 81, "physical": 80},
            {"name": "Nikola Milenkovic",     "position": "CB",  "overall": 79, "pace": 68, "shooting": 38, "passing": 64, "dribbling": 58, "defending": 81, "physical": 82},
            {"name": "Harry Toffolo",         "position": "LB",  "overall": 74, "pace": 76, "shooting": 50, "passing": 68, "dribbling": 70, "defending": 72, "physical": 66},
            {"name": "Nicolas Dominguez",     "position": "CDM", "overall": 77, "pace": 68, "shooting": 62, "passing": 74, "dribbling": 74, "defending": 76, "physical": 74},
            {"name": "Ryan Yates",            "position": "CM",  "overall": 75, "pace": 66, "shooting": 60, "passing": 70, "dribbling": 68, "defending": 74, "physical": 78},
            {"name": "Morgan Gibbs-White",    "position": "CAM", "overall": 81, "pace": 78, "shooting": 74, "passing": 78, "dribbling": 84, "defending": 48, "physical": 68},
            {"name": "Callum Hudson-Odoi",    "position": "LW",  "overall": 78, "pace": 86, "shooting": 70, "passing": 70, "dribbling": 82, "defending": 38, "physical": 62},
            {"name": "Anthony Elanga",        "position": "RW",  "overall": 78, "pace": 90, "shooting": 68, "passing": 66, "dribbling": 80, "defending": 38, "physical": 64},
            {"name": "Chris Wood",            "position": "ST",  "overall": 78, "pace": 72, "shooting": 80, "passing": 60, "dribbling": 64, "defending": 36, "physical": 82},
        ]
    },

    "Bournemouth": {
        "formation": "4-2-3-1",
        "players": [
            {"name": "Neto",                  "position": "GK",  "overall": 79, "pace": 50, "shooting": 12, "passing": 60, "dribbling": 46, "defending": 14, "physical": 76, "gk_diving": 80, "gk_handling": 78, "gk_kicking": 75, "gk_positioning": 79, "gk_reflexes": 80},
            {"name": "Adam Smith",            "position": "RB",  "overall": 73, "pace": 74, "shooting": 50, "passing": 66, "dribbling": 66, "defending": 72, "physical": 68},
            {"name": "Lloyd Kelly",           "position": "CB",  "overall": 77, "pace": 78, "shooting": 35, "passing": 64, "dribbling": 60, "defending": 78, "physical": 78},
            {"name": "Marcos Senesi",         "position": "CB",  "overall": 77, "pace": 72, "shooting": 36, "passing": 64, "dribbling": 58, "defending": 79, "physical": 80},
            {"name": "Milos Kerkez",          "position": "LB",  "overall": 78, "pace": 84, "shooting": 54, "passing": 70, "dribbling": 74, "defending": 74, "physical": 68},
            {"name": "Lewis Cook",            "position": "CDM", "overall": 76, "pace": 64, "shooting": 58, "passing": 76, "dribbling": 72, "defending": 76, "physical": 72},
            {"name": "Tyler Adams",           "position": "CM",  "overall": 76, "pace": 72, "shooting": 58, "passing": 72, "dribbling": 72, "defending": 76, "physical": 74},
            {"name": "Justin Kluivert",       "position": "CAM", "overall": 79, "pace": 82, "shooting": 74, "passing": 74, "dribbling": 80, "defending": 42, "physical": 68},
            {"name": "Dango Ouattara",        "position": "RW",  "overall": 78, "pace": 92, "shooting": 70, "passing": 66, "dribbling": 80, "defending": 36, "physical": 64},
            {"name": "Antoine Semenyo",       "position": "LW",  "overall": 77, "pace": 88, "shooting": 70, "passing": 62, "dribbling": 78, "defending": 36, "physical": 66},
            {"name": "Evanilson",             "position": "ST",  "overall": 79, "pace": 84, "shooting": 78, "passing": 62, "dribbling": 76, "defending": 36, "physical": 72},
        ]
    },

    "Brentford": {
        "formation": "4-3-3",
        "players": [
            {"name": "Mark Flekken",          "position": "GK",  "overall": 78, "pace": 50, "shooting": 12, "passing": 64, "dribbling": 48, "defending": 14, "physical": 76, "gk_diving": 79, "gk_handling": 78, "gk_kicking": 76, "gk_positioning": 79, "gk_reflexes": 80},
            {"name": "Aaron Hickey",          "position": "RB",  "overall": 77, "pace": 80, "shooting": 58, "passing": 68, "dribbling": 72, "defending": 74, "physical": 70},
            {"name": "Nathan Collins",        "position": "CB",  "overall": 77, "pace": 76, "shooting": 38, "passing": 64, "dribbling": 60, "defending": 79, "physical": 80},
            {"name": "Ethan Pinnock",         "position": "CB",  "overall": 76, "pace": 72, "shooting": 36, "passing": 60, "dribbling": 56, "defending": 78, "physical": 80},
            {"name": "Rico Henry",            "position": "LB",  "overall": 76, "pace": 80, "shooting": 52, "passing": 68, "dribbling": 72, "defending": 72, "physical": 66},
            {"name": "Mathias Jensen",        "position": "CM",  "overall": 76, "pace": 66, "shooting": 64, "passing": 76, "dribbling": 74, "defending": 68, "physical": 68},
            {"name": "Christian Norgaard",    "position": "CDM", "overall": 78, "pace": 62, "shooting": 58, "passing": 74, "dribbling": 70, "defending": 80, "physical": 78},
            {"name": "Vitaly Janelt",         "position": "CM",  "overall": 75, "pace": 66, "shooting": 62, "passing": 72, "dribbling": 72, "defending": 70, "physical": 72},
            {"name": "Keane Lewis-Potter",    "position": "LW",  "overall": 75, "pace": 82, "shooting": 68, "passing": 64, "dribbling": 76, "defending": 36, "physical": 66},
            {"name": "Yoane Wissa",           "position": "ST",  "overall": 79, "pace": 86, "shooting": 76, "passing": 64, "dribbling": 78, "defending": 36, "physical": 70},
            {"name": "Bryan Mbeumo",          "position": "RW",  "overall": 82, "pace": 82, "shooting": 78, "passing": 72, "dribbling": 82, "defending": 42, "physical": 68},
        ]
    },

    "Crystal Palace": {
        "formation": "4-3-3",
        "players": [
            {"name": "Dean Henderson",        "position": "GK",  "overall": 80, "pace": 50, "shooting": 12, "passing": 62, "dribbling": 48, "defending": 14, "physical": 78, "gk_diving": 82, "gk_handling": 81, "gk_kicking": 76, "gk_positioning": 83, "gk_reflexes": 82},
            {"name": "Nathaniel Clyne",       "position": "RB",  "overall": 72, "pace": 78, "shooting": 48, "passing": 64, "dribbling": 66, "defending": 72, "physical": 64},
            {"name": "Marc Guehi",            "position": "CB",  "overall": 82, "pace": 74, "shooting": 36, "passing": 68, "dribbling": 64, "defending": 83, "physical": 78},
            {"name": "Joachim Andersen",      "position": "CB",  "overall": 80, "pace": 66, "shooting": 38, "passing": 68, "dribbling": 60, "defending": 82, "physical": 80},
            {"name": "Tyrick Mitchell",       "position": "LB",  "overall": 77, "pace": 80, "shooting": 50, "passing": 68, "dribbling": 70, "defending": 74, "physical": 66},
            {"name": "Eberechi Eze",          "position": "CAM", "overall": 83, "pace": 80, "shooting": 78, "passing": 80, "dribbling": 86, "defending": 46, "physical": 66},
            {"name": "Adam Wharton",          "position": "CDM", "overall": 78, "pace": 66, "shooting": 58, "passing": 76, "dribbling": 72, "defending": 78, "physical": 76},
            {"name": "Jefferson Lerma",       "position": "CM",  "overall": 76, "pace": 66, "shooting": 60, "passing": 70, "dribbling": 68, "defending": 78, "physical": 80},
            {"name": "Michael Olise",         "position": "RW",  "overall": 84, "pace": 84, "shooting": 80, "passing": 78, "dribbling": 87, "defending": 40, "physical": 66},
            {"name": "Ismaila Sarr",          "position": "LW",  "overall": 78, "pace": 90, "shooting": 70, "passing": 66, "dribbling": 80, "defending": 38, "physical": 68},
            {"name": "Jean-Philippe Mateta",  "position": "ST",  "overall": 79, "pace": 80, "shooting": 78, "passing": 62, "dribbling": 72, "defending": 36, "physical": 78},
        ]
    },

    "Everton": {
        "formation": "4-4-2",
        "players": [
            {"name": "Jordan Pickford",       "position": "GK",  "overall": 83, "pace": 52, "shooting": 14, "passing": 64, "dribbling": 52, "defending": 16, "physical": 76, "gk_diving": 85, "gk_handling": 84, "gk_kicking": 80, "gk_positioning": 86, "gk_reflexes": 87},
            {"name": "Seamus Coleman",        "position": "RB",  "overall": 74, "pace": 72, "shooting": 52, "passing": 66, "dribbling": 66, "defending": 74, "physical": 68},
            {"name": "James Tarkowski",       "position": "CB",  "overall": 79, "pace": 62, "shooting": 40, "passing": 64, "dribbling": 56, "defending": 81, "physical": 84},
            {"name": "Jarrad Branthwaite",    "position": "CB",  "overall": 80, "pace": 74, "shooting": 38, "passing": 66, "dribbling": 62, "defending": 81, "physical": 80},
            {"name": "Vitaliy Mykolenko",     "position": "LB",  "overall": 74, "pace": 78, "shooting": 50, "passing": 66, "dribbling": 68, "defending": 72, "physical": 64},
            {"name": "Idrissa Gueye",         "position": "CDM", "overall": 78, "pace": 68, "shooting": 58, "passing": 74, "dribbling": 74, "defending": 80, "physical": 74},
            {"name": "James Garner",          "position": "CM",  "overall": 75, "pace": 68, "shooting": 62, "passing": 76, "dribbling": 72, "defending": 68, "physical": 68},
            {"name": "Abdoulaye Doucoure",    "position": "CM",  "overall": 78, "pace": 72, "shooting": 68, "passing": 72, "dribbling": 76, "defending": 70, "physical": 76},
            {"name": "Dwight McNeil",         "position": "LM",  "overall": 76, "pace": 72, "shooting": 68, "passing": 72, "dribbling": 76, "defending": 44, "physical": 64},
            {"name": "Iliman Ndiaye",         "position": "RM",  "overall": 77, "pace": 82, "shooting": 70, "passing": 68, "dribbling": 80, "defending": 40, "physical": 64},
            {"name": "Dominic Calvert-Lewin", "position": "ST",  "overall": 78, "pace": 78, "shooting": 78, "passing": 60, "dribbling": 68, "defending": 38, "physical": 80},
        ]
    },

    "Wolves": {
        "formation": "4-3-3",
        "players": [
            {"name": "Jose Sa",               "position": "GK",  "overall": 80, "pace": 52, "shooting": 12, "passing": 62, "dribbling": 48, "defending": 14, "physical": 78, "gk_diving": 81, "gk_handling": 80, "gk_kicking": 77, "gk_positioning": 81, "gk_reflexes": 82},
            {"name": "Nelson Semedo",         "position": "RB",  "overall": 79, "pace": 88, "shooting": 54, "passing": 68, "dribbling": 76, "defending": 76, "physical": 68},
            {"name": "Max Kilman",            "position": "CB",  "overall": 79, "pace": 72, "shooting": 36, "passing": 66, "dribbling": 62, "defending": 80, "physical": 80},
            {"name": "Craig Dawson",          "position": "CB",  "overall": 74, "pace": 60, "shooting": 34, "passing": 60, "dribbling": 52, "defending": 76, "physical": 82},
            {"name": "Rayan Ait-Nouri",       "position": "LB",  "overall": 79, "pace": 86, "shooting": 56, "passing": 70, "dribbling": 76, "defending": 74, "physical": 68},
            {"name": "Joao Gomes",            "position": "CDM", "overall": 78, "pace": 70, "shooting": 58, "passing": 72, "dribbling": 74, "defending": 78, "physical": 78},
            {"name": "Tommy Doyle",           "position": "CM",  "overall": 75, "pace": 68, "shooting": 62, "passing": 74, "dribbling": 74, "defending": 66, "physical": 68},
            {"name": "Pablo Sarabia",         "position": "CAM", "overall": 78, "pace": 74, "shooting": 74, "passing": 78, "dribbling": 78, "defending": 46, "physical": 64},
            {"name": "Pedro Neto",            "position": "LW",  "overall": 82, "pace": 91, "shooting": 74, "passing": 78, "dribbling": 85, "defending": 40, "physical": 62},
            {"name": "Hwang Hee-chan",        "position": "RW",  "overall": 78, "pace": 86, "shooting": 74, "passing": 66, "dribbling": 78, "defending": 40, "physical": 72},
            {"name": "Matheus Cunha",         "position": "ST",  "overall": 82, "pace": 82, "shooting": 76, "passing": 72, "dribbling": 84, "defending": 38, "physical": 68},
        ]
    },

    "Sunderland": {
        "formation": "4-2-3-1",
        "players": [
            {"name": "Anthony Patterson",     "position": "GK",  "overall": 75, "pace": 50, "shooting": 10, "passing": 58, "dribbling": 44, "defending": 12, "physical": 74, "gk_diving": 76, "gk_handling": 75, "gk_kicking": 72, "gk_positioning": 76, "gk_reflexes": 77},
            {"name": "Trai Hume",             "position": "RB",  "overall": 72, "pace": 76, "shooting": 48, "passing": 62, "dribbling": 64, "defending": 70, "physical": 64},
            {"name": "Luke O'Nien",           "position": "CB",  "overall": 71, "pace": 66, "shooting": 34, "passing": 58, "dribbling": 54, "defending": 72, "physical": 72},
            {"name": "Daniel Ballard",        "position": "CB",  "overall": 72, "pace": 64, "shooting": 32, "passing": 58, "dribbling": 52, "defending": 73, "physical": 74},
            {"name": "Dennis Cirkin",         "position": "LB",  "overall": 72, "pace": 74, "shooting": 48, "passing": 62, "dribbling": 64, "defending": 70, "physical": 62},
            {"name": "Pierre Ekwah",          "position": "CDM", "overall": 73, "pace": 66, "shooting": 54, "passing": 68, "dribbling": 68, "defending": 72, "physical": 72},
            {"name": "Dan Neil",              "position": "CM",  "overall": 72, "pace": 64, "shooting": 56, "passing": 70, "dribbling": 68, "defending": 66, "physical": 66},
            {"name": "Patrick Roberts",       "position": "RW",  "overall": 73, "pace": 80, "shooting": 64, "passing": 66, "dribbling": 76, "defending": 36, "physical": 58},
            {"name": "Jobe Bellingham",       "position": "CAM", "overall": 76, "pace": 72, "shooting": 66, "passing": 74, "dribbling": 76, "defending": 52, "physical": 64},
            {"name": "Jack Clarke",           "position": "LW",  "overall": 74, "pace": 82, "shooting": 64, "passing": 64, "dribbling": 76, "defending": 36, "physical": 60},
            {"name": "Wilson Isidor",         "position": "ST",  "overall": 73, "pace": 82, "shooting": 70, "passing": 56, "dribbling": 68, "defending": 32, "physical": 68},
        ]
    },

    "Leeds United": {
        "formation": "4-2-3-1",
        "players": [
            {"name": "Illan Meslier",         "position": "GK",  "overall": 76, "pace": 52, "shooting": 12, "passing": 60, "dribbling": 46, "defending": 14, "physical": 76, "gk_diving": 77, "gk_handling": 76, "gk_kicking": 74, "gk_positioning": 77, "gk_reflexes": 78},
            {"name": "Jayden Bogle",          "position": "RB",  "overall": 74, "pace": 80, "shooting": 52, "passing": 64, "dribbling": 68, "defending": 70, "physical": 66},
            {"name": "Pascal Struijk",        "position": "CB",  "overall": 76, "pace": 70, "shooting": 34, "passing": 62, "dribbling": 56, "defending": 77, "physical": 78},
            {"name": "Joe Rodon",             "position": "CB",  "overall": 76, "pace": 66, "shooting": 32, "passing": 62, "dribbling": 54, "defending": 78, "physical": 78},
            {"name": "Junior Firpo",          "position": "LB",  "overall": 74, "pace": 76, "shooting": 50, "passing": 64, "dribbling": 68, "defending": 70, "physical": 66},
            {"name": "Ilia Gruev",            "position": "CDM", "overall": 73, "pace": 62, "shooting": 54, "passing": 70, "dribbling": 66, "defending": 72, "physical": 70},
            {"name": "Ethan Ampadu",          "position": "CM",  "overall": 75, "pace": 68, "shooting": 56, "passing": 72, "dribbling": 70, "defending": 74, "physical": 68},
            {"name": "Brenden Aaronson",      "position": "CAM", "overall": 75, "pace": 78, "shooting": 66, "passing": 72, "dribbling": 74, "defending": 48, "physical": 66},
            {"name": "Wilfried Gnonto",       "position": "LW",  "overall": 74, "pace": 84, "shooting": 64, "passing": 64, "dribbling": 76, "defending": 36, "physical": 60},
            {"name": "Crysencio Summerville", "position": "RW",  "overall": 78, "pace": 90, "shooting": 70, "passing": 66, "dribbling": 80, "defending": 36, "physical": 60},
            {"name": "Patrick Bamford",       "position": "ST",  "overall": 75, "pace": 72, "shooting": 74, "passing": 62, "dribbling": 68, "defending": 34, "physical": 72},
        ]
    },
}