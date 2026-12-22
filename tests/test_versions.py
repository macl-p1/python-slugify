from slugify.versions import version_key


def test_versions_sort_numerically():
    assert version_key("1.2") < version_key("1.10")
    assert sorted(["1.10", "1.2", "1.9"], key=version_key) == ["1.2", "1.9", "1.10"]
