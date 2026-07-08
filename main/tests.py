from django.test import TestCase
from django.urls import reverse

from .models import API, Docs, Endpoint, Params


class APIDocsPageTests(TestCase):
    def test_docs_page_shows_api_details_and_endpoint_params(self):
        api = API.objects.create(
            name="Weather API",
            description="Provides weather information",
            hidden_name="weather",
        )
        docs = Docs.objects.create(api=api, base_url="https://api.example.com")
        endpoint = Endpoint.objects.create(
            docs=docs,
            name="Get Weather",
            method="GET",
            path="/weather",
        )
        Params.objects.create(
            params=endpoint,
            param="city",
            type="STRING",
            desc="City name",
        )

        response = self.client.get(reverse("apidocs", args=[api.hidden_name]))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, api.name)
        self.assertContains(response, docs.base_url)
        self.assertContains(response, endpoint.name)
        self.assertContains(response, "GET /weather")
        self.assertContains(response, "city")
        self.assertContains(response, "City name")
