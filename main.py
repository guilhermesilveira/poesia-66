# ──────────────────────────────────────────────────────────────
#  6×6 Word-Square de Nomes Brasileiros (Programação Inteira)
#  Requer: pip install ortools
# ──────────────────────────────────────────────────────────────
from ortools.sat.python import cp_model

# ───── 1. Lista de nomes (todos ASCII, 6 letras, sem duplicatas) ─────
BASE_NAMES = """
RAFAEL DANILO RENATO TALITA GILMAR CINTIA MARINA CARLOS ROBSON SANDRA
MATEUS THIAGO SAMUEL VICTOR WAGNER CASSIO ISABEL LORENA SERGIO RUBENS
ANGELA ANDREA MAICON WILSON HEITOR OTAVIO RAMIRO RANIEL MATIAS MICHEL
OLIVIA MILENA INACIO ISAURA KARINE KELVIN KLEBER GLORIA LEONEL MANUEL
MARCOS MARISA HELENA FLAVIA ERASMO MURILO DAYANE CARMEN CAMILA CELINA
CLEBER DALTON AFONSO MARTIM ALEXIS ALEXIA ALMIRA AMANDA ARTHUR AURORA
BETINA BRENDA BRUNNA CALEBE CAIQUE CAMILO DANIEL CICERO DEBORA ARIELA
DENISE DIRCEU MIRELA EDISON ELIANA ELIANE ELVIRA EMILIA EMILIO VIVIAN
ESTELA ESTHER EVELIN FELIPE GASTON GENARO GERSON GISELE BIANCA AMELIA
VERENA ITAMAR IVANIR JADSON JAKSON JAMILA JESICA JOELMA MAGALI MIRTES
ALISSA ALVARO AMALIA ANGELO CARINA DONATO ENRICO FLAVIO GASPAR GILVAN
HECTOR HELLEN LILIAN MELINA MICAEL MIKAEL MIRIAM MOISES MONICA NATHAN
OLIVER PALOMA PIETRA PIETRO RAISSA ROMERO SABINA SELENA SERENA SILVIA
TOBIAS URSULA XAVIER XIMENA YASMIN
""".strip().split()

ADDED_50 = """
WESLEY VALDIR WALTER SIDNEY RENATA RONALD CLEUSA HERMES PEROLA TAINAN
ROGERI ALCINO ALFRED ADALTO GUSTAV MARLON CRISTI SERGIA SANDRO MARIZA
REGINA MANOEL LENIRA SILVIO TARSIS ADELIA ARLENE CELINO LEONID ISAIAS
BRASIL JOSIAS JONATA JARDEL MARINE LEONAR NOEMIA NELSON NILTON ORLAND
OTILIA PAULOS RAQUEL SABINE SALOME TEREZA URBANO VAGNER VIRGIL WILMAR
""".strip().split()

NAMES = list(dict.fromkeys(BASE_NAMES + ADDED_50))  # garante ordem e remove duplicatas
SIZE = 6
assert all(len(n) == SIZE for n in NAMES)


# Sanidade: todos têm 6 caracteres?
assert all(len(n) == 6 for n in NAMES), "Algum nome não tem 6 letras!"

N = len(NAMES)   # 135
L = 6            # lado do quadrado

# Matriz com códigos de letras (A-Z → 0-25)
letters = [[ord(n[p]) - 65 for p in range(L)] for n in NAMES]

# ───── 2. Modelo CP-SAT ─────
m = cp_model.CpModel()

rows = [m.NewIntVar(0, N - 1, f"R{i}") for i in range(L)]
cols = [m.NewIntVar(0, N - 1, f"C{j}") for j in range(L)]

# (opcional) forçar 12 nomes distintos – remove se quiser repetir
m.AddAllDifferent(rows + cols)

# Variáveis de célula (i, j)
cell = [[m.NewIntVar(0, 25, f"L_{i}_{j}") for j in range(L)] for i in range(L)]

for i in range(L):
    for j in range(L):
        # linha i, posição j
        m.AddElement(rows[i], [letters[n][j] for n in range(N)], cell[i][j])
        # coluna j, posição i
        m.AddElement(cols[j], [letters[n][i] for n in range(N)], cell[i][j])

# sem objetivo numérico – só precisamos de uma solução factível
m.Minimize(0)

# ───── 3. Resolver ─────
solver = cp_model.CpSolver()
solver.parameters.max_time_in_seconds = 5 * 60  # limite de tempo de 5 minutos
status = solver.Solve(m)

# ───── 4. Exibir resultado ─────
if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    print("\n╔═════════════╗")
    for i in range(L):
        word = NAMES[solver.Value(rows[i])]
        print("║", word, "║")
    print("╚═════════════╝\n")

    print("Colunas (na mesma ordem):")
    for j in range(L):
        print(NAMES[solver.Value(cols[j])])
else:
    print("Nenhuma solução encontrada dentro do tempo-limite :(")
