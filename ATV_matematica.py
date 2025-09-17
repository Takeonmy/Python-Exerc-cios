total_alunos = 1000
so_a = 250     # Apenas Vôlei
so_b = 100    # Apenas Futsal
so_c = 331    # Apenas Handebol
ab = 67       # Vôlei e Futsal, mas não Handebol
bc = 49        # Futsal e Handebol, mas não Vôlei
ac = 100     # Vôlei e Handebol, mas não Futsal
abc = 88      # Praticam os três esportes
pelo_menos_um = so_a + so_b + so_c + ab + bc + ac + abc
# Alunos que não praticam nenhum esporte
nenhum = total_alunos - pelo_menos_um
print("----- RESULTADOS DA PESQUISA -----")
print(f"Apenas Vôlei: {so_a}")
print(f"Apenas Futsal: {so_b}")
print(f"Apenas Handebol: {so_c}")
print(f"Vôlei e Futsal (sem Handebol): {ab}")
print(f"Futsal e Handebol (sem Vôlei): {bc}")
print(f"Vôlei e Handebol (sem Futsal): {ac}")
print(f"Todos os três esportes: {abc}")
print(f"Alunos que praticam pelo menos um esporte: {pelo_menos_um}")
print(f"Alunos que não praticam nenhum esporte: {nenhum}")
