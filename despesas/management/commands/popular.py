from datetime import date, timedelta

from django.core.management.base import BaseCommand

from despesas.models import Categoria, Despesa


class Command(BaseCommand):
    help = "Popula o banco com dados fictícios da Fundação SpeedWagon"

    def handle(self, *args, **options):
        if Despesa.objects.exists():
            self.stdout.write("O banco já possui despesas. Nada foi criado.")
            return

        nomes = ["Alimentação", "Transporte", "Lazer", "Moradia", "Saúde", "Missão Secreta"]
        cat = {n: Categoria.objects.get_or_create(nome=n)[0] for n in nomes}

        # (descrição, valor, categoria, pagamento, status, dias atrás)
        dados = [
            ("Ração para os cães da fundação", 85.90, "Alimentação", "pix", "paga", 2),
            ("Almoço de negócios em Nova York", 142.50, "Alimentação", "cartao", "paga", 5),
            ("Passagem aérea para o Egito", 3200.00, "Transporte", "cartao", "pendente", 7),
            ("Combustível do helicóptero", 890.00, "Transporte", "boleto", "paga", 10),
            ("Ingressos do museu de arte", 120.00, "Lazer", "dinheiro", "paga", 12),
            ("Cinema com a equipe", 64.00, "Lazer", "pix", "cancelada", 15),
            ("Aluguel do escritório", 2500.00, "Moradia", "boleto", "pendente", 3),
            ("Conta de energia da mansão", 430.75, "Moradia", "boleto", "paga", 20),
            ("Reforma do telhado", 1800.00, "Moradia", "cartao", "pendente", 25),
            ("Consulta médica de rotina", 250.00, "Saúde", "pix", "paga", 8),
            ("Remédios para dor nas costas", 97.30, "Saúde", "dinheiro", "paga", 18),
            ("Exame de sangue", 180.00, "Saúde", "pix", "pendente", 1),
            ("Investigação da Máscara de Pedra", 5000.00, "Missão Secreta", "boleto", "pendente", 4),
            ("Equipamento de rastreamento", 1350.00, "Missão Secreta", "cartao", "paga", 30),
            ("Disfarces para infiltração", 420.00, "Missão Secreta", "dinheiro", "cancelada", 22),
            ("Café para a equipe de pesquisa", 38.40, "Alimentação", "dinheiro", "paga", 0),
            ("Táxi até o aeroporto", 76.20, "Transporte", "pix", "pendente", 6),
        ]

        hoje = date.today()
        for descricao, valor, categoria, pagamento, status, dias in dados:
            data = hoje - timedelta(days=dias)
            Despesa.objects.create(
                descricao=descricao,
                valor=valor,
                categoria=cat[categoria],
                forma_pagamento=pagamento,
                status=status,
                data=data,
                data_pagamento=data if status == "paga" else None,
            )

        self.stdout.write(self.style.SUCCESS(
            f"{len(cat)} categorias e {len(dados)} despesas criadas."
        ))