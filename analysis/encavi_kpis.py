"""KPIs ENCAVI que fundamentan el Documento Maestro de Diseño Estratégico.

Uso:
    pip install pyreadr pandas numpy
    python analysis/encavi_kpis.py /ruta/a/ENCAVI_data.RData

Todas las estimaciones son poblacionales (factor de expansión w_personas_cal).
Códigos de no respuesta (8/9/88/99/8888/9999) se excluyen del denominador.
"""

import sys

import numpy as np
import pandas as pd
import pyreadr

NR = {8, 9, 88, 99, 888, 999, 8888, 9999}
W = "w_personas_cal"

IPAQ = {1: "bajo", 2: "moderado", 3: "alto"}
SEXO = {1: "hombres", 2: "mujeres"}
EDAD5 = {1: "15-19", 2: "20-29", 3: "30-49", 4: "50-64", 5: "65+"}


def wpct(df, var, filt=None):
    d = df if filt is None else df[filt]
    d = d[[var, W]].dropna()
    d = d[~d[var].isin(NR)]
    return (d.groupby(var)[W].sum() / d[W].sum() * 100).round(1)


def wmean(df, var, filt=None):
    d = df if filt is None else df[filt]
    d = d[[var, W]].dropna()
    d = d[~d[var].isin(NR)]
    return round(np.average(d[var], weights=d[W]), 1)


def main(path):
    df = pyreadr.read_r(path)["encavi2"]
    print(f"n muestral: {len(df)}")

    print("\n== Actividad física (IPAQ, % poblacional) ==")
    print(wpct(df, "valor_ipaq").rename(IPAQ))
    for s, name in SEXO.items():
        print(name, dict(wpct(df, "valor_ipaq", df.sexo == s).rename(IPAQ)))
    for e, name in EDAD5.items():
        print(name, dict(wpct(df, "valor_ipaq", df.edad5 == e).rename(IPAQ)))
    for q in range(1, 6):
        print(f"quintil {q}", dict(wpct(df, "valor_ipaq", df.quintiles == q).rename(IPAQ)))
    con_disc = df.discapacidad == 2
    print("con discapacidad", dict(wpct(df, "valor_ipaq", con_disc).rename(IPAQ)))

    print("\n== Estado nutricional (IMC autorreportado) ==")
    d = df[df.p5_11a.between(30, 250) & df.p5_11b.between(120, 220)].copy()
    d["imc"] = d.p5_11a / (d.p5_11b / 100) ** 2
    tot = d[W].sum()
    for label, lo, hi in [("sobrepeso", 25, 30), ("obesidad", 30, 999), ("exceso de peso", 25, 999)]:
        pct = d.loc[d.imc.between(lo, hi, inclusive="left"), W].sum() / tot * 100
        print(f"{label}: {pct:.1f}%")
    for s, name in SEXO.items():
        ds = d[d.sexo == s]
        print(name, "obesidad:", round(ds.loc[ds.imc >= 30, W].sum() / ds[W].sum() * 100, 1))
    for q in (1, 5):
        dq = d[d.quintiles == q]
        print(f"Q{q} obesidad:", round(dq.loc[dq.imc >= 30, W].sum() / dq[W].sum() * 100, 1))

    print("\n== Calidad de vida (WHOQOL-BREF 0-100) por nivel IPAQ ==")
    for dom in ("BREF_FIS", "BREF_PSI"):
        for lvl, name in IPAQ.items():
            print(dom, name, wmean(df, dom, df.valor_ipaq == lvl))
    for s, name in SEXO.items():
        print("BREF_PSI", name, wmean(df, "BREF_PSI", df.sexo == s))
    print("BREF_FIS 65+:", wmean(df, "BREF_FIS", df.edad5 == 5))

    print("\n== Condiciones de salud ==")
    print("discapacidad (2=con):", dict(wpct(df, "discapacidad")))
    print("condiciones crónicas (1=0, 2=1, 3=2+):", dict(wpct(df, "sum_cro_cat")))
    # En p2_1 la escala 1-10 hace válidos los valores 8 y 9; solo 88/99 son no respuesta
    d = df[df.p2_1.between(1, 10)][["p2_1", W]].dropna()
    print("salud autoevaluada 1-10 (media):", round(np.average(d.p2_1, weights=d[W]), 2))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "ENCAVI_data.RData")
