from models.base import model_to_dict


def test_model_to_dict(get_dummy_model_instance, article_data_iso_format):
    result = model_to_dict(get_dummy_model_instance)

    assert result == article_data_iso_format
