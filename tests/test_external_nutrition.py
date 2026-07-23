from app.services.external_nutrition import enrich_recipe_with_external_data
from unittest.mock import patch

def test_enrich_uses_external_value(mocker):
    mocker.patch(
        "app.services.external_nutrition.fetch_protein_from_external_api",
        return_value=40.0,
    )
    result = enrich_recipe_with_external_data("Лосось", base_protein=30.0)
    assert result == 35.0

def test_mock_exception(mocker):
    mocker.patch(
        "app.services.external_nutrition.fetch_protein_from_external_api",
        side_effect=Exception("network down"),
    )
    result = enrich_recipe_with_external_data("Лосось", base_protein=30.0)
    assert result == 30.0

@patch("app.services.external_nutrition.fetch_protein_from_external_api", return_value=40.0)
def test_enrich_uses_external_value_patch(mock_fetch):
    result = enrich_recipe_with_external_data("Лосось", base_protein=30.0)
    assert result == 35.0
    mock_fetch.assert_called_once_with("Лосось")