"""Base SINTETICA para demonstracao, nao evidencia clinica."""
import random
from datetime import date, timedelta
from faker import Faker

TOTAL = 1000
EMAIL = 'admin@neuropsico.com'


def limitar(valor, minimo, maximo):
    return max(minimo, min(maximo, int(round(valor))))


def gerar_matriz():
    import numpy as np
    rng = np.random.default_rng(20261125)
    z = rng.normal(size=TOTAL)
    estudos = np.clip(np.rint(12 + 3*z + rng.normal(0,.65,TOTAL)), 4, 20).astype(int)
    idades = np.clip(np.rint(62 - 10*z + rng.normal(0,2.5,TOTAL)), 40, 85).astype(int)
    tempos = np.clip(np.rint(150 - 32*z + rng.normal(0,8,TOTAL)), 60, 290).astype(int)
    tempos_a = np.clip(np.rint(55 - 10*z + rng.normal(0,2.5,TOTAL)), 20, 100).astype(int)
    tempos_a = np.minimum(tempos_a, tempos)
    X = np.column_stack([estudos, -idades, -tempos, -tempos_a]).astype(float)
    X = (X-X.mean(axis=0))/X.std(axis=0)
    R = X.T @ X / TOTAL
    def coluna(alvo, media, escala):
        # Ajusta os coeficientes depois de arredondar e limitar os escores.
        alvo = np.asarray(alvo)
        ruido = rng.normal(size=TOTAL)
        ruido -= X @ np.linalg.lstsq(X, ruido, rcond=None)[0]
        ruido /= ruido.std()
        ajuste = alvo.copy()
        melhor = None
        for _ in range(200):
            beta = np.linalg.solve(R, ajuste)
            var = float(beta @ R @ beta)
            y = np.clip(np.rint(media + escala*(X @ beta + np.sqrt(max(.01,1-var))*ruido)),0,15).astype(int)
            atual = np.corrcoef(np.column_stack([X,y]),rowvar=False)[-1,:4]
            erro = np.max(np.abs(atual-alvo))
            if melhor is None or erro < melhor[0]:
                melhor = (erro,y.copy())
            if erro < .004:
                break
            ajuste += .45*(alvo-atual)
        if melhor[0] > .015:
            raise RuntimeError(f'Correlacao fora da tolerancia: {melhor[0]:.4f}')
        return melhor[1]
    curvas = np.column_stack([coluna([r]*4,m,2.0) for r,m in zip([.80,.79,.75,.72,.70],[5,7,9,10,11])])
    lista_b = coluna([.60]*4,5,1.8)
    return estudos, idades, tempos, tempos_a, curvas, lista_b


def conferir():
    import numpy as np
    e,i,b,a,c,l = gerar_matriz()
    print('Pearson: escolaridade | idade | TMT-A | TMT-B')
    for nome,y in zip(['A1','A2','A3','A4','A5','B'],[*c.T,l]):
        print(nome, ' | '.join(f'{np.corrcoef(y,x)[0,1]:+.3f}' for x in [e,i,a,b]))


def gerar_dados():
    rng = random.Random(42)
    fake = Faker('pt_BR')
    fake.seed_instance(42)
    import numpy as np
    gerador = np.random.default_rng(42)
    estudos, idades, tempos, tempos_a, curvas, lista_b = gerar_matriz()
    for inicio in range(TOTAL):
            j = 0
            estudo = int(estudos[inicio])
            curva = curvas[inicio].tolist()
            nivel = sum(curva)/5
            a1,a2,a3,a4,a5 = curva
            rng.randint(40,85)  # preserva a sequencia aleatoria anterior
            idade = int(idades[inicio])
            dia = date.today() - timedelta(days=rng.randint(0,365))
            nascimento = dia.replace(year=dia.year-idade, day=min(dia.day, 28))
            tempo_b = int(tempos[inicio])
            tempo_a = int(tempos_a[inicio])
            validas = limitar(9 + nivel*1.5 + rng.gauss(0,3),0,40)
            intervalos = [0]*4
            for _ in range(validas):
                intervalos[rng.choices(range(4),weights=[4,3,2,1])[0]] += 1
            repeticoes = rng.randint(0,3)
            yield dict(nome=f'TESTE_{inicio+j+1:04d}_{fake.name()}', estudo=estudo, nascimento=nascimento, sexo=rng.choice(['Masculino','Feminino']), dia=dia, sono=rng.randint(5,9), curva=curva, b=int(lista_b[inicio]), a6=limitar(a5-rng.randint(0,3),0,15), a7=limitar(a5-rng.randint(0,4),0,15), reconhecimento=limitar(a5+2+rng.gauss(0,1),0,15), tempo_a=tempo_a, tempo_b=tempo_b, erros_a=rng.randint(0,3), erros_b=rng.randint(0,5), validas=validas, repeticoes=repeticoes, intervalos=intervalos)


def popular_banco():
    from app import create_app, db
    from app.models import Profissional, Paciente, Avaliacao, RAVLT, TMT, FluenciaVerbal
    app = create_app()
    with app.app_context():
        profissional = Profissional.query.filter_by(email=EMAIL).first()
        if profissional is None:
            raise RuntimeError(f'Profissional {EMAIL} nao encontrado. Nenhum dado alterado.')
        if Paciente.query.filter(Paciente.nome.startswith('TESTE_', autoescape=True)).count():
            print('Ja existem pacientes TESTE_. Execute a limpeza antes de continuar.')
            return
        try:
            for d in gerar_dados():
                p = Paciente(nome=d['nome'], data_nascimento=d['nascimento'], sexo=d['sexo'], anos_estudo=d['estudo'])
                av = Avaliacao(paciente=p, profissional=profissional, data=d['dia'], horas_sono_anterior=d['sono'], queixa_atual='Registro ficticio para demonstracao.', observacao='Dados sinteticos; nao utilizar clinicamente.')
                a1,a2,a3,a4,a5 = d['curva']
                av.ravlt = RAVLT(quantidade_a1=a1, quantidade_a2=a2, quantidade_a3=a3, quantidade_a4=a4, quantidade_a5=a5, quantidade_lista_b=d['b'], quantidade_a6=d['a6'], quantidade_a7=d['a7'], reconhecimento=d['reconhecimento'])
                av.tmt = TMT(tempo_a=d['tempo_a'], tempo_b=d['tempo_b'], erros_a=d['erros_a'], erros_b=d['erros_b'])
                i1,i2,i3,i4 = d['intervalos']
                av.fluencia_verbal = FluenciaVerbal(
                    tipo="Semântica",
                    categoria="Animais",
                    total_palavras=d["validas"] + d["repeticoes"],
                    respostas_validas=d["validas"],
                    repeticoes=d["repeticoes"],
                    palavras_0_15=i1,
                    palavras_16_30=i2,
                    palavras_31_45=i3,
                    palavras_46_60=i4
                )
                db.session.add(av)
            db.session.commit()
        except Exception:
            db.session.rollback()
            raise
        print(f'{TOTAL} pacientes, avaliacoes e resultados de cada teste criados. Profissional preservado.')


if __name__ == '__main__':
    import sys
    conferir()
    if "--conferir" not in sys.argv:
        popular_banco()
