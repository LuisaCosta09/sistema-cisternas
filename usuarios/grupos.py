from django.contrib.auth.models import Group, Permission

NOME_GRUPO_OPERADOR = "Operador"

MODELOS_OPERACIONAIS = [
    ("cisternas", "cisterna"),
    ("monitoramentos", "monitoramento"),
    ("alertas", "alerta"),
    ("abastecimentos", "abastecimento"),
]


def obter_grupo_operador():
    """Devolve o grupo Operador, criando-o com as permissões se ainda não existir."""
    grupo, criado = Group.objects.get_or_create(name=NOME_GRUPO_OPERADOR)

    if criado:
        permissoes = []

        for app, modelo in MODELOS_OPERACIONAIS:
            codigos = [f"{acao}_{modelo}" for acao in ("view", "add", "change", "delete")]
            permissoes += list(
                Permission.objects.filter(
                    content_type__app_label=app,
                    codename__in=codigos,
                )
            )

        # Cada usuário comum pode ver e editar o próprio perfil.
        permissoes += list(
            Permission.objects.filter(
                content_type__app_label="usuarios",
                codename__in=["view_usuario", "change_usuario"],
            )
        )

        grupo.permissions.set(permissoes)

    return grupo