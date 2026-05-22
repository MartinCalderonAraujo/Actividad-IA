import pandas as pd
import numpy as np
import logging
import os

os.makedirs('logs', exist_ok=True)

logger = logging.getLogger('limpieza')

if not logger.handlers:

    handler = logging.FileHandler(
        'logs/limpieza.log',
        encoding='utf-8'
    )

    formatter = logging.Formatter(
        '%(asctime)s - %(levelname)s - %(message)s'
    )

    handler.setFormatter(formatter)

    logger.addHandler(handler)

    logger.setLevel(logging.INFO)


def limpiar_csv(file_path, output_path):

    logger.info('Inicio limpieza')

    df = pd.read_csv(file_path)

    logger.info(f'Registros originales: {len(df)}')

    columnas_importantes = [
        'nombre',
        'especie',
        'raza',
        'edad_años',
        'peso_kg',
        'fecha_consulta',
        'dueño_nombre',
        'dueño_email',
        'motivo_consulta',
        'costo_consulta'
    ]

    df = df.dropna(
        subset=columnas_importantes,
        how='all'
    )

    logger.info(
        f'Registros después eliminar vacíos: {len(df)}'
    )

    df = df.drop_duplicates(
        subset=[
            'nombre',
            'dueño_email',
            'fecha_consulta',
            'motivo_consulta'
        ]
    )

    logger.info(
        f'Registros después eliminar duplicados: {len(df)}'
    )

    columnas_numericas = [
        'edad_años',
        'peso_kg',
        'costo_consulta'
    ]

    for columna in columnas_numericas:

        df[columna] = pd.to_numeric(
            df[columna],
            errors='coerce'
        )

    df.loc[
        df['edad_años'] < 0,
        'edad_años'
    ] = np.nan

    df.loc[
        df['peso_kg'] > 150,
        'peso_kg'
    ] = np.nan

    df.loc[
        df['peso_kg'] <= 0,
        'peso_kg'
    ] = np.nan

    for columna in ['edad_años', 'peso_kg']:

        mediana = (
            df.groupby('especie')[columna]
            .transform('median')
        )

        df[columna] = (
            df[columna]
            .fillna(mediana)
        )

    df.to_csv(output_path, index=False)

    logger.info('Limpieza finalizada')