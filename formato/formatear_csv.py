import pandas as pd
import logging
import os

os.makedirs('logs', exist_ok=True)

logger = logging.getLogger('formato')

if not logger.handlers:

    handler = logging.FileHandler(
        'logs/formato.log',
        encoding='utf-8'
    )

    formatter = logging.Formatter(
        '%(asctime)s - %(levelname)s - %(message)s'
    )

    handler.setFormatter(formatter)

    logger.addHandler(handler)

    logger.setLevel(logging.INFO)


def formatear_csv(file_path, output_path):

    logger.info('Inicio formateo')

    df = pd.read_csv(file_path)

    columnas_texto = [
        'nombre',
        'especie',
        'raza',
        'dueño_nombre',
        'dueño_email',
        'motivo_consulta'
    ]

    for columna in columnas_texto:

        df[columna] = (
            df[columna]
            .astype(str)
            .str.strip()
        )

    df['nombre'] = (
        df['nombre']
        .str.title()
    )

    df['especie'] = (
        df['especie']
        .str.lower()
        .replace({
            'cat': 'gato',
            'gata': 'gato',
            'gato': 'gato',
            'perra': 'perro',
            'perro': 'perro'
        })
    )

    df['raza'] = (
        df['raza']
        .str.title()
    )

    df['dueño_nombre'] = (
        df['dueño_nombre']
        .str.title()
    )

    df['dueño_email'] = (
        df['dueño_email']
        .str.lower()
    )

    df['motivo_consulta'] = (
        df['motivo_consulta']
        .str.capitalize()
    )

    df['fecha_consulta'] = pd.to_datetime(
        df['fecha_consulta'],
        format='mixed',
        dayfirst=True
    )

    df['fecha_consulta'] = (
        df['fecha_consulta']
        .dt.strftime('%Y-%m-%d')
    )

    df['edad_años'] = (
        df['edad_años']
        .round(0)
    )

    df['peso_kg'] = (
        df['peso_kg']
        .round(1)
    )

    df = df.sort_values(
        by='id_mascota'
    )

    df.to_csv(output_path, index=False)

    logger.info('Formateo finalizado')