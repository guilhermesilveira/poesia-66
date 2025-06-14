# ──────────────────────────────────────────────────────────────
#  6×6 Word-Square de Nomes Brasileiros (Programação Inteira)
#  Requer: pip install ortools
# ──────────────────────────────────────────────────────────────
from pathlib import Path
import random
from ortools.sat.python import cp_model

def load_names(pattern: str = "*.txt") -> list[str]:
    """Carrega nomes de todos os arquivos .txt e remove duplicados.

    Arquivos como ``requirements.txt`` s\u00e3o ignorados para evitar
    conte\u00fado que n\u00e3o seja uma lista de nomes.
    """
    paths = [p for p in Path().glob(pattern) if p.name != "requirements.txt"]
    names = []
    for path in paths:
        with path.open(encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    names.append(line)

    seen = set()
    unique = []
    for n in names:
        if n not in seen:
            seen.add(n)
            unique.append(n)
    return unique


# ───── 1. Lista de nomes (todos ASCII, 6 letras, sem duplicatas) ─────
NAMES = load_names()
SIZE = 6
assert all(len(n) == SIZE for n in NAMES)

# exibe o total de nomes apos a filtragem/limpeza
N = len(NAMES)
print(f"Total de nomes limpos encontrados: {N}")

# Sanidade: todos têm 6 caracteres?
assert all(len(n) == 6 for n in NAMES), "Algum nome não tem 6 letras!"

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
# inicia o solver com um seed aleat\u00f3rio para variar o ponto de partida a
# cada execu\u00e7\u00e3o
solver.parameters.random_seed = random.randint(0, 2**31 - 1)
solver.parameters.max_time_in_seconds = 10 * 60  # limite de tempo de 10 minutos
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
