from limpieza.limpiar_csv import limpiar_csv
from formato.formatear_csv import formatear_csv
from transformacion.transformar_csv import transformar_csv

limpiar_csv(
    'data/raw/mascotas.csv',
    'data/processed/datos_limpios.csv'
)

formatear_csv(
    'data/processed/datos_limpios.csv',
    'data/processed/datos_formato.csv'
)

transformar_csv(
    'data/processed/datos_formato.csv',
    'data/processed/mascotas_clean.csv'
)

print('Proceso terminado')