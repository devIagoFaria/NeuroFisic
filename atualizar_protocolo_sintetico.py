from app import create_app, db
from app.models import Avaliacao, Paciente, FluenciaVerbal

app = create_app()

with app.app_context():

    registros = (
        FluenciaVerbal.query
        .join(
            Avaliacao,
            FluenciaVerbal.avaliacao_id == Avaliacao.id
        )
        .join(
            Paciente,
            Avaliacao.paciente_id == Paciente.id
        )
        .filter(
            Paciente.nome.startswith("TESTE_", autoescape=True),
            FluenciaVerbal.tipo.is_(None),
            FluenciaVerbal.categoria.is_(None)
        )
        .all()
    )

    for registro in registros:

        registro.tipo = "Semântica"
        registro.categoria = "Animais"

    db.session.commit()

    print(
        f"{len(registros)} registros sintéticos atualizados."
    )