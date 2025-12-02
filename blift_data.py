"""
BLIFT - Datos de Tablas de Productos
=====================================
Configuraciones de datos para las diferentes tablas de productos BLIFT.
"""

# Polipastos de Cadena
POLIPASTOS_CADENA = {
    'name': 'Polipastos de Cadena',
    'footer': 'Polipasto de Cadena',
    'headers': [
        ("Capacidad\nde\ncarga", "(Kg)"),
        ("FEM / ISO", "–"),
        ("Ramales", "–"),
        ("Velocidad\nde\nelevación", "(m/min)"),
        ("Potencia\nmotor\nelevación", "(Kw)")
    ],
    'data': [
        ["250kg*", "3m / M6", "1", "8 / 2", "0.75 / 0.18"],
        ["250kg", "1Am / M4", "1", "16 / 4", "0.75 / 0.18"],
        ["320kg", "2m / M5", "1", "8 / 2", "0.75 / 0.18"],
        ["500kg*", "1Am / M4", "1", "8 / 2", "0.75 / 0.18"],
        ["500kg", "3m / M6", "1", "8 / 2", "1.9 / 0.45"],
        ["500kg", "2m / M5", "1", "16 / 4", "1.9 / 0.45"],
        ["630kg", "2m / M5", "2", "4 / 1", "0.75 / 0.18"],
        ["630kg", "3m / M6", "1", "8 / 2", "1.9 / 0.45"],
        ["1000kg*", "1Am / M4", "2", "4 / 1", "0.75 / 0.18"],
        ["1000kg", "2m / M5", "1", "8 / 2", "1.9 / 0.45"],
        ["1000kg", "1Am / M4", "1", "16 / 4", "3.5 / 0.86"],
        ["1600kg", "3m / M6", "2", "4 / 1", "1.9 / 0.45"],
        ["1600kg", "2m / M5", "1", "8 / 2", "3.5 / 0.86"],
        ["2000kg*", "2m / M5", "2", "4 / 1", "1.9 / 0.45"],
        ["2000kg", "1Am / M4", "1", "8 / 2", "3.5 / 0.86"],
        ["2000kg", "2m / M5", "1", "6.3 / 1.6", "3.5 / 0.86"],
        ["2500kg", "2m / M5", "2", "4 / 1", "3.5 / 0.86"],
        ["2500kg", "1Am / M4", "1", "6.3 / 1.6", "3.5 / 0.86"],
        ["3200kg", "1Am / M4", "2", "4 / 1", "3.5 / 0.86"],
        ["3200kg", "3m / M6", "2", "3.2 / 0.75", "3.5 / 0.86"],
        ["4000kg", "2m / M5", "2", "3.2 / 0.75", "3.5 / 0.86"],
        ["4000kg", "1Am / M4", "2", "4 / 1", "3.5 / 0.86"],
        ["5000kg", "1Am / M4", "2", "3.2 / 0.75", "3.5 / 0.86"],
    ],
    'col_widths': [1.4, 1.1, 0.9, 1.5, 1.3],
    'filename': 'polipasto-cadena-tabla.png'
}

# Polipasto Monorraíl 3.2T
POLIPASTOS_MONORRAIL_3_2T = {
    'name': 'Polipasto Monorraíl 3.2T',
    'footer': 'Polipasto Monorraíl 3.2T',
    'headers': [
        ("Altura", "(m)"),
        ("Grupo\nde\ntrabajo", "FEM/ISO"),
        ("Velocidad\nde\nelevación", "(m/min)"),
        ("Potencia\nmotor\nelevación", "(Kw)"),
        ("Apertura de\ncarro", "(mm)"),
        ("Potencia\nmotor\ntraslación", "(Kw)")
    ],
    'data': [
        ["6", "2m/M5", "0.8/5", "0.45 / 3.2", "250-350", "0.64"],
        ["9*", "2m/M5", "0.8/5", "0.45 / 3.2", "250-350", "0.64"],
        ["12", "2m/M5", "0.8/5", "0.45 / 3.2", "250-350", "0.64"],
    ],
    'col_widths': [1.0, 1.2, 1.4, 1.5, 1.5, 1.4],
    'filename': 'polipasto-monorrail-3_2t-tabla.png'
}

# Polipasto Monorraíl 5T
POLIPASTOS_MONORRAIL_5T = {
    'name': 'Polipasto Monorraíl 5T',
    'footer': 'Polipasto Monorraíl 5T',
    'headers': [
        ("Altura", "(m)"),
        ("Grupo\nde\ntrabajo", "FEM/ISO"),
        ("Velocidad\nde\nelevación", "(m/min)"),
        ("Potencia\nmotor\nelevación", "(Kw)"),
        ("Apertura de\ncarro", "(mm)"),
        ("Potencia\nmotor\ntraslación", "(Kw)")
    ],
    'data': [
        ["6", "2m/M5", "0.8/5", "1 / 6.1", "250-400", "0.64"],
        ["9*", "2m/M5", "0.8/5", "1 / 6.1", "250-400", "0.64"],
        ["12", "2m/M5", "0.8/5", "1 / 6.1", "250-400", "0.64"],
        ["15", "2m/M5", "0.8/5", "1 / 6.1", "250-400", "0.64"],
        ["18", "2m/M5", "0.8/5", "1 / 6.1", "250-400", "0.64"],
    ],
    'col_widths': [1.0, 1.2, 1.4, 1.5, 1.5, 1.4],
    'filename': 'polipasto-monorrail-5t-tabla.png'
}

# Polipasto Monorraíl 6.3T
POLIPASTOS_MONORRAIL_6_3T = {
    'name': 'Polipasto Monorraíl 6.3T',
    'footer': 'Polipasto Monorraíl 6.3T',
    'headers': [
        ("Altura", "(m)"),
        ("Grupo de\ntrabajo", "FEM/ISO"),
        ("Velocidad\nde\nelevación", "(m/min)"),
        ("Potencia\nmotor\nelevación", "(Kw)"),
        ("Apertura de\ncarro", "(mm)"),
        ("Potencia\nmotor\ntraslación", "(Kw)")
    ],
    'data': [
        ["6", "1Am(M4)", "0.8/5", "1.25 / 7.5", "250-400", "0.64"],
        ["9*", "1Am(M4)", "0.8/5", "1.25 / 7.5", "250-400", "0.64"],
        ["12", "1Am(M4)", "0.8/5", "1.25 / 7.5", "250-400", "0.64"],
        ["15", "1Am(M4)", "0.8/5", "1.25 / 7.5", "250-400", "0.64"],
        ["18", "1Am(M4)", "0.8/5", "1.25 / 7.5", "250-400", "0.64"],
    ],
    'col_widths': [1.0, 1.2, 1.4, 1.5, 1.5, 1.4],
    'filename': 'polipasto-monorrail-6_3t-tabla.png'
}

# Polipasto Monorraíl 10T
POLIPASTOS_MONORRAIL_10T = {
    'name': 'Polipasto Monorraíl 10T',
    'footer': 'Polipasto Monorraíl 10T',
    'headers': [
        ("Altura", "(m)"),
        ("Grupo\nde\ntrabajo", "FEM/ISO"),
        ("Velocidad\nde\nelevación", "(m/min)"),
        ("Potencia\nmotor\nelevación", "(Kw)"),
        ("Apertura de\ncarro", "(mm)"),
        ("Potencia\nmotor\ntraslación", "(Kw)")
    ],
    'data': [
        ["6", "2m(M5)", "0.8/5", "1.5 / 9.5", "250-400", "0.96"],
        ["9*", "2m(M5)", "0.8/5", "1.5 / 9.5", "250-400", "0.96"],
        ["12", "2m(M5)", "0.8/5", "1.5 / 9.5", "250-400", "0.96"],
        ["15", "2m(M5)", "0.8/5", "1.5 / 9.5", "250-400", "0.96"],
        ["18", "2m(M5)", "0.8/5", "1.5 / 9.5", "250-400", "0.96"],
    ],
    'col_widths': [1.0, 1.2, 1.4, 1.5, 1.5, 1.4],
    'filename': 'polipasto-monorrail-10t-tabla.png'
}

# Polipasto Monorraíl 12,5T
POLIPASTOS_MONORRAIL_12_5T = {
    'name': 'Polipasto Monorraíl 12.5T',
    'footer': 'Polipasto Monorraíl 12.5T',
    'headers': [
        ("Altura", "(m)"),
        ("Grupo\nde\ntrabajo", "FEM/ISO"),
        ("Velocidad\nde\nelevación", "(m/min)"),
        ("Potencia\nmotor\nelevación", "(Kw)"),
        ("Apertura de\ncarro", "(mm)"),
        ("Potencia\nmotor\ntraslación", "(Kw)")
    ],
    'data': [
        ["6", "1Am(M4)", "0.8/5", "2 / 12.5", "250-400", "0.96"],
        ["9*", "1Am(M4)", "0.8/5", "2 / 12.5", "250-400", "0.96"],
        ["12", "1Am(M4)", "0.8/5", "2 / 12.5", "250-400", "0.96"],
        ["15", "1Am(M4)", "0.8/5", "2 / 12.5", "250-400", "0.96"],
        ["18", "1Am(M4)", "0.8/5", "2 / 12.5", "250-400", "0.96"],
    ],
    'col_widths': [1.0, 1.2, 1.4, 1.5, 1.5, 1.4],
    'filename': 'polipasto-monorrail-12_5t-tabla.png'
}

# Polipasto Birraíl 3.2T
POLIPASTOS_BIRRAIL_3_2T = {
    'name': 'Polipasto Birraíl 3.2T',
    'footer': 'Polipasto Birraíl 3.2T',
    'headers': [
        ("Altura", "(m)"),
        ("Grupo\nde\ntrabajo", "FEM/GB"),
        ("Velocidad\nde\nelevación", "(m/min)"),
        ("Potencia\nmotor\nelevación", "(Kw)"),
        ("Luz de\ncarro", "(m/m)"),
        ("Potencia\nmotor\ntraslación", "(Kw)")
    ],
    'data': [
        ["6", "2m(M5)", "0.8/5", "0.45/3.2", "1400", "2*0.31"],
        ["9", "2m(M5)", "0.8/5", "0.45/3.2", "1400", "2*0.31"],
        ["12", "2m(M5)", "0.8/5", "0.45/3.2", "1700", "2*0.31"],
    ],
    'col_widths': [1.0, 1.2, 1.4, 1.5, 1.3, 1.4],
    'filename': 'polipasto-birrail-3_2t-tabla.png'
}

# Polipasto Birraíl 5T
POLIPASTOS_BIRRAIL_5T = {
    'name': 'Polipasto Birraíl 5T',
    'footer': 'Polipasto Birraíl 5T',
    'headers': [
        ("Altura", "(m)"),
        ("Grupo\nde\ntrabajo", "FEM/GB"),
        ("Velocidad \nde\nelevación", "(m/min)"),
        ("Potencia\nmotor\nelevación", "(Kw)"),
        ("Luz de\ncarro", "(m/m)"),
        ("Potencia\nmotor\ntraslación", "(Kw)")
    ],
    'data': [
        ["6", "2m(M5)", "0.8/5", "1/6.1", "1400", "2*0.31"],
        ["9", "2m(M5)", "0.8/5", "1/6.1", "1400", "2*0.31"],
        ["12", "2m(M5)", "0.8/5", "1/6.1", "1700", "2*0.31"],
        ["15", "2m(M5)", "0.8/5", "1/6.1", "2000", "2*0.31"],
        ["18", "2m(M5)", "0.8/5", "1/6.1", "2400", "2*0.31"],
    ],
    'col_widths': [1.0, 1.2, 1.4, 1.5, 1.3, 1.4],
    'filename': 'polipasto-birrail-5t-tabla.png'
}

# Polipasto Birraíl 6.3T
POLIPASTOS_BIRRAIL_6_3T = {
    'name': 'Polipasto Birraíl 6.3T',
    'footer': 'Polipasto Birraíl 6.3T',
    'headers': [
        ("Altura", "(m)"),
        ("Grupo\nde\ntrabajo", "FEM/GB"),
        ("Velocidad \nde\nelevación", "(m/min)"),
        ("Potencia\nmotor\nelevación", "(Kw)"),
        ("Luz de\ncarro", "(m/m)"),
        ("Potencia\nmotor\ntraslación", "(Kw)")
    ],
    'data': [
        ["6", "1Am(M4)", "0.8/5", "1.5/7.5", "1400", "2*0.31"],
        ["9", "1Am(M4)", "0.8/5", "1.5/7.5", "1400", "2*0.31"],
        ["12", "1Am(M4)", "0.8/5", "1.5/7.5", "1700", "2*0.31"],
        ["15", "1Am(M4)", "0.8/5", "1.5/7.5", "2000", "2*0.31"],
        ["18", "1Am(M4)", "0.8/5", "1.5/7.5", "2400", "2*0.31"],
    ],
    'col_widths': [1.0, 1.2, 1.4, 1.5, 1.3, 1.4],
    'filename': 'polipasto-birrail-6_3t-tabla.png'
}

# Polipasto Birraíl 10T
POLIPASTOS_BIRRAIL_10T = {
    'name': 'Polipasto Birraíl 10T',
    'footer': 'Polipasto Birraíl 10T',
    'headers': [
        ("Altura", "(m)"),
        ("Grupo\nde\ntrabajo", "FEM/GB"),
        ("Velocidad\nde\nelevación", "(m/min)"),
        ("Potencia\nmotor\nelevación", "(Kw)"),
        ("Luz de\ncarro", "(m/m)"),
        ("Potencia\nmotor\ntraslación", "(Kw)")
    ],
    'data': [
        ["6", "2m(M5)", "0.8/5", "1.5/9.5", "1400", "2*0.44"],
        ["9", "2m(M5)", "0.8/5", "1.5/9.5", "1400", "2*0.44"],
        ["12", "2m(M5)", "0.8/5", "1.5/9.5", "1700", "2*0.44"],
        ["15", "2m(M5)", "0.8/5", "1.5/9.5", "2000", "2*0.44"],
        ["18", "2m(M5)", "0.8/5", "1.5/9.5", "2400", "2*0.44"],
    ],
    'col_widths': [1.0, 1.2, 1.4, 1.5, 1.3, 1.4],
    'filename': 'polipasto-birrail-10t-tabla.png'
}

# Polipasto Birraíl 12.5T
POLIPASTOS_BIRRAIL_12_5T = {
    'name': 'Polipasto Birraíl 12.5T',
    'footer': 'Polipasto Birraíl 12.5T',
    'headers': [
        ("Altura", "(m)"),
        ("Grupo\nde\ntrabajo", "FEM/GB"),
        ("Velocidad\nde\nelevación", "(m/min)"),
        ("Potencia\nmotor\nelevación", "(Kw)"),
        ("Luz de\ncarro", "(m/m)"),
        ("Potencia\nmotor\ntraslación", "(Kw)")
    ],
    'data': [
        ["6", "2m(M5)", "0.8/5", "2/12.5", "1400", "2*0.44"],
        ["9", "2m(M5)", "0.8/5", "2/12.5", "1400", "2*0.44"],
        ["12", "2m(M5)", "0.8/5", "2/12.5", "1700", "2*0.44"],
        ["15", "2m(M5)", "0.8/5", "2/12.5", "2000", "2*0.44"],
        ["18", "2m(M5)", "0.8/5", "2/12.5", "2400", "2*0.44"],
    ],
    'col_widths': [1.0, 1.2, 1.4, 1.5, 1.3, 1.4],
    'filename': 'polipasto-birrail-12_5t-tabla.png'
}

# TESTEROS MONORRAÍL
TESTEROS_MONORRAIL = {
    'name': 'Testeros Monorraíl',
    'footer': 'Testeros Monorraíl',
    'headers': [
        ("Diámetro\nRueda", "(mm)"),
        ("Altura", "(mm)"),
        ("Luz entre\nRuedas", "(mm)"),
        ("Carga", "(Tm)")
    ],
    'data': [
        ["125", "200-250", "1800-2700", "131-189"],
        ["160", "200-250", "1800-3100", "167-242"],
        ["200", "300-350", "2200-4100", "291-567"],
        ["250", "350", "3800-4100", "665-697"],
    ],
    'col_widths': [1.1, 1.0, 1.2, 1.0],
    'filename': 'testeros-monorrail-tabla.png'
}

# TESTEROS BIRRAÍL
TESTEROS_BIRRAIL = {
    'name': 'Testeros Birraíl',
    'footer': 'Testeros Birraíl',
    'headers': [
        ("Diámetro\nRueda", "(mm)"),
        ("Altura", "(mm)"),
        ("Luz entre\nRuedas", "(mm)"),
        ("Carga", "(Tm)")
    ],
    'data': [
        ["160", "250", "2800", "239"],
        ["200", "300", "2800-4100", "374-535"],
        ["250", "350-400", "2800-4500", "521-820"],
    ],
    'col_widths': [1.1, 1.0, 1.2, 1.0],
    'filename': 'testeros-birrail-tabla.png'
}

# TESTEROS BOGIES
TESTEROS_BOGIES = {
    'name': 'Testeros Bogies',
    'footer': 'Testeros Bogies',
    'headers': [
        ("Diámetro\nRueda", "(mm)"),
        ("Altura", "(mm)"),
        ("Luz entre\nRuedas", "(mm)"),
        ("Carga", "(Tm)")
    ],
    'data': [
        ["200", "300", "1200-2000", "472-658"],
        ["250", "350", "1400-2000", "693-887"],
        ["320", "400", "1400-2100", "1011-1215"],
    ],
    'col_widths': [1.1, 1.0, 1.2, 1.0],
    'filename': 'testeros-bogies-tabla.png'
}

# Diccionario con todas las tablas disponibles
ALL_TABLES = {
    'polipastos_cadena': POLIPASTOS_CADENA,
    'polipastos_monorrail_3_2t': POLIPASTOS_MONORRAIL_3_2T,
    'polipastos_monorrail_5t': POLIPASTOS_MONORRAIL_5T,
    'polipastos_monorrail_6_3t': POLIPASTOS_MONORRAIL_6_3T,
    'polipastos_monorrail_10t': POLIPASTOS_MONORRAIL_10T,
    'polipastos_monorrail_12_5t': POLIPASTOS_MONORRAIL_12_5T,
    'polipastos_birrail_3_2t': POLIPASTOS_BIRRAIL_3_2T,
    'polipastos_birrail_5t': POLIPASTOS_BIRRAIL_5T,
    'polipastos_birrail_6_3t': POLIPASTOS_BIRRAIL_6_3T,
    'polipastos_birrail_10t': POLIPASTOS_BIRRAIL_10T,
    'polipastos_birrail_12_5t': POLIPASTOS_BIRRAIL_12_5T,
    'testeros_monorrail': TESTEROS_MONORRAIL,
    'testeros_birrail': TESTEROS_BIRRAIL,
    'testeros_bogies': TESTEROS_BOGIES,
}


