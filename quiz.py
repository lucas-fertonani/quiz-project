from perguntas import perguntas_quiz

count_right = 0
count_wrong = 0

print("="*30)
print("BEM VINDO AO QUIZ SOBRE TECNOLOGIA E PROGRAMAÇÃO!")
print('='*30)
print()

perguntas_quiz()

#IFS

for p in perguntas_quiz():
    res = input(p["pergunta"])
    if p["pergunta"] == p["resposta"]:
        print("CORRETO!")
        count_right += 1
    elif res.strip().lower() == p["resposta"].lower():
        print("CORRETO")
        count_right += 1
    else:
        print("ERRADO")
        count_wrong += 1

print(f"PLACAR FINAL => ERRADO: {count_wrong}, CORRETAS: {count_right}")    
    