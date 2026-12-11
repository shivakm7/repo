from exporter.exporter import is_anomaly


def test_threshold():
    assert is_anomaly(95.0)
    assert not is_anomaly(90.0)
