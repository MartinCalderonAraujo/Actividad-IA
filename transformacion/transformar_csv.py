import pandas as pd
import logging
import os

os.makedirs('logs', exist_ok=True)

logger = logging.getLogger('transformacion')

if not logger.handlers:

    handler = logging.FileHandler(
        'logs/transformacion.log',
        encoding='utf-8'
    )

    formatter = logging.Formatter(
        '%(asctime)s - %(levelname)s - %(message)s'
    )

    handler.setFormatter(formatter)

    logger.addHandler(handler)

    logger.setLevel(logging.INFO)


def transformar_csv(file_path, output_path):

    logger.info('Inicio transformación')

    df = pd.read_csv(file_path)

    def rango_peso(peso):

        if peso < 4:
            return 'bajo'

        elif peso < 15:
            return 'normal'

        elif peso < 40:
            return 'alto'

        else:
            return 'obeso'

    df['rango_peso'] = (
        df['peso_kg']
        .apply(rango_peso)
    )

    df['fecha_consulta'] = pd.to_datetime(
        df['fecha_consulta']
    )

    df['mes_consulta'] = (
        df['fecha_consulta']
        .dt.month
    )

    df['año_consulta'] = (
        df['fecha_consulta']
        .dt.year
    )

    primera_visita = (
        df.groupby('dueño_email')['fecha_consulta']
        .transform('min')
    )

    df['años_cliente'] = (
        (
            df['fecha_consulta'] - primera_visita
        ).dt.days / 365
    ).round(2)

    df = pd.get_dummies(
        df,
        columns=['especie']
    )

    df.to_csv(output_path, index=False)

    logger.info('Transformación finalizada')