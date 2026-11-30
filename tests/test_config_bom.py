from twine import utils


def test_get_config_reads_utf8_bom(tmp_path):
    config_path = tmp_path / "pypirc"
    config_path.write_bytes(
        b"\xef\xbb\xbf[distutils]\n"
        b"index-servers =\n"
        b"    pypi\n"
        b"\n"
        b"[pypi]\n"
        b"username = test-user\n"
        b"password = test-password\n"
    )

    config = utils.get_config(str(config_path))

    assert config["pypi"]["username"] == "test-user"
    assert config["pypi"]["password"] == "test-password"
