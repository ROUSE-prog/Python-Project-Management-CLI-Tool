from utils.file_handler import save_data, load_data


def test_save_and_load_data(tmp_path):
    file_path = tmp_path / "sample.json"
    data = [{"name": "Steven"}]

    save_data(file_path, data)
    loaded_data = load_data(file_path)

    assert loaded_data == data
