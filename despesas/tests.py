from django.test import TestCase
from django.utils import timezone
from datetime import timedelta
from django.db.models import ProtectedError
from .models import Categoria, Despesa
from .forms import DespesaForm
from django.urls import reverse


class DespesaFormTest(TestCase):

    def setUp(self):
        self.categoria = Categoria.objects.create(
            nome="Alimentação"
        )

        self.dados_validos = {
            "descricao": "Compra de alimentos",
            "valor": "150.00",
            "categoria": self.categoria.id,
            "forma_pagamento": "pix",
            "status": "pendente",
            "data": timezone.localdate().isoformat(),
        }
        
    def test_nao_permite_valor_zero(self):
        dados = self.dados_validos.copy()
        dados["valor"] = "0.00"

        form = DespesaForm(data=dados)

        self.assertFalse(form.is_valid())
        self.assertIn("valor", form.errors)
        
    def test_nao_permite_data_futura(self):
        dados = self.dados_validos.copy()
        data_futura = timezone.localdate() + timedelta(days=1)
        dados["data"] = data_futura.isoformat()

        form = DespesaForm(data=dados)

        self.assertFalse(form.is_valid())
        self.assertIn("data", form.errors)
        
    def test_preenche_data_pagamento_ao_marcar_como_paga(self):
        dados = self.dados_validos.copy()
        dados["status"] = "paga"

        form = DespesaForm(data=dados)

        self.assertTrue(form.is_valid())

        despesa = form.save()

        self.assertEqual(
            despesa.data_pagamento,
            timezone.localdate()
        )
        
    def test_nao_permite_excluir_categoria_com_despesas(self):
        Despesa.objects.create(
            descricao="Compra de alimentos",
            valor=150.00,
            categoria=self.categoria,
            forma_pagamento="pix",
            status="pendente",
            data=timezone.localdate(),
        )

        with self.assertRaises(ProtectedError):
            self.categoria.delete()
            
    def test_bloqueia_edicao_de_despesas_pagas_e_canceladas(self):
        for status in ["paga", "cancelada"]:
            with self.subTest(status=status):
                despesa = Despesa.objects.create(
                    descricao="Despesa de teste",
                    valor=150.00,
                    categoria=self.categoria,
                    forma_pagamento="pix",
                    status=status,
                    data=timezone.localdate(),
                )

                resposta = self.client.get(
                    reverse("editar_despesa", args=[despesa.id])
                )

                self.assertRedirects(
                    resposta,
                    reverse("listar_despesas")
                )

                despesa.refresh_from_db()
                self.assertEqual(despesa.descricao, "Despesa de teste")
                
    def test_bloqueia_exclusao_de_despesa_paga(self):
        despesa = Despesa.objects.create(
            descricao="Despesa protegida",
            valor=150.00,
            categoria=self.categoria,
            forma_pagamento="pix",
            status="paga",
            data=timezone.localdate(),
        )

        resposta = self.client.post(
            reverse("excluir_despesa", args=[despesa.id])
        )

        self.assertRedirects(
            resposta,
            reverse("listar_despesas")
        )

        self.assertTrue(
            Despesa.objects.filter(id=despesa.id).exists()
        )