#!/usr/bin/env python3
"""Calcula p95 nearest-rank desde mediciones reales ingresadas por el equipo."""
import csv
import math
import sys
from collections import defaultdict
from pathlib import Path

CAMPOS = ('fecha_hora', 'vista', 'visual', 'tipo_duracion', 'duracion_ms', 'condiciones', 'archivo_evidencia')

def main():
    if len(sys.argv) != 2:
        raise SystemExit('Uso: python calcular_p95.py mediciones.csv')
    origen = Path(sys.argv[1])
    destino = origen.with_name('p95_calculado.csv')
    if destino.exists():
        raise SystemExit(f'No se sobrescribe {destino}; renombre el archivo anterior antes de continuar.')
    grupos = defaultdict(list)
    with origen.open(encoding='utf-8-sig', newline='') as f:
        reader = csv.DictReader(f, delimiter=';')
        if not reader.fieldnames or any(c not in reader.fieldnames for c in CAMPOS):
            raise SystemExit('El CSV debe tener las columnas de la plantilla, separadas por punto y coma.')
        for numero, fila in enumerate(reader, start=2):
            try:
                if any(not (fila.get(c) or '').strip() for c in CAMPOS):
                    raise ValueError('faltan campos')
                tiempo = float(fila['duracion_ms'].strip().replace(',', '.'))
                if not math.isfinite(tiempo) or tiempo < 0:
                    raise ValueError('duración inválida')
            except ValueError as e:
                raise SystemExit(f'Fila {numero}: {e}. Complete todos los campos con datos reales.')
            clave = tuple(fila[c].strip() for c in ('vista', 'visual', 'tipo_duracion', 'condiciones'))
            grupos[clave].append(tiempo)
    if not grupos:
        raise SystemExit('No hay mediciones. Complete la plantilla con tiempos reales antes de calcular.')
    with destino.open('x', encoding='utf-8', newline='') as f:
        writer = csv.writer(f, delimiter=';')
        writer.writerow(['vista', 'visual', 'tipo_duracion', 'condiciones', 'n', 'p95_ms_nearest_rank', 'observacion'])
        for (vista, visual, tipo, condiciones), valores in sorted(grupos.items()):
            valores.sort()
            n = len(valores)
            p95 = valores[math.ceil(0.95 * n) - 1]
            observacion = 'Pocas mediciones: interpretar con cautela' if n < 20 else 'Comparar con el criterio del informe'
            writer.writerow([vista, visual, tipo, condiciones, n, p95, observacion])
            print(f'{vista} / {visual} / {tipo}: n={n}, p95={p95:g} ms; {observacion}')
    print(f'Resultado: {destino}. Adjunte siempre las mediciones y capturas originales.')

if __name__ == '__main__':
    main()
