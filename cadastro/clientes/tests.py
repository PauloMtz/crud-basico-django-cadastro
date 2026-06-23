from django.test import TestCase
from django.urls import reverse

from clientes.models import Cliente, Endereco


class ClienteDetailViewTests(TestCase):
	def setUp(self):
		self.endereco = Endereco.objects.create(
			cep="01001-000",
			rua="Praca da Se",
			bairro="Se",
			cidade="Sao Paulo",
			estado="SP",
		)
		self.cliente = Cliente.objects.create(
			nome="Maria Silva",
			email="maria@example.com",
			endereco=self.endereco,
		)

	def test_detail_view_displays_selected_cliente(self):
		response = self.client.get(reverse("cliente_detalhes", kwargs={"pk": self.cliente.pk}))

		self.assertEqual(response.status_code, 200)
		self.assertContains(response, self.cliente.nome)
		self.assertContains(response, self.cliente.email)
		self.assertContains(response, self.endereco.rua)

	def test_list_view_contains_detail_link_on_cliente_name(self):
		response = self.client.get(reverse("cliente_lista"))

		self.assertContains(response, reverse("cliente_detalhes", kwargs={"pk": self.cliente.pk}))

	def test_export_view_returns_excel_compatible_csv(self):
		response = self.client.get(reverse("cliente_exportar"))

		self.assertEqual(response.status_code, 200)
		self.assertEqual(response["Content-Disposition"], 'attachment; filename="clientes.csv"')
		self.assertIn("text/csv", response["Content-Type"])
		content = response.content.decode("utf-8-sig")
		self.assertIn("Nome;Email;CEP;Rua;Bairro;Cidade;UF", content)
		self.assertIn("Maria Silva;maria@example.com;01001-000;Praca da Se;Se;Sao Paulo;SP", content)
