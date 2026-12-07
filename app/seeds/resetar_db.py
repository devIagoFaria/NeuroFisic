
from app import create_app, db
from app.models import Paciente, Avaliacao, Profissional


def limpar_dados_teste():

    app = create_app()

    with app.app_context():

        try:
            pacientes = Paciente.query.filter(
                Paciente.nome.startswith(
                    "TESTE_", autoescape=True
                )
            ).all()

            total_pacientes = len(pacientes)
            total_avaliacoes = 0

            for paciente in pacientes:

                avaliacoes = Avaliacao.query.filter_by(
                    paciente_id=paciente.id
                ).all()

                total_avaliacoes += len(avaliacoes)

                for avaliacao in avaliacoes:
                    db.session.delete(avaliacao)

                db.session.flush()
                db.session.delete(paciente)

            db.session.commit()

            print("Limpeza concluída com sucesso!")
            print(f"Pacientes excluídos: {total_pacientes}")
            print(f"Avaliações excluídas: {total_avaliacoes}")
            print(f"Profissionais mantidos: {Profissional.query.count()}")
            print(f"Pacientes restantes: {Paciente.query.count()}")
            print(f"Avaliações restantes: {Avaliacao.query.count()}")

        except Exception as erro:
            db.session.rollback()
            print(f"Erro durante a limpeza: {erro}")
            raise


if __name__ == "__main__":
    limpar_dados_teste()
