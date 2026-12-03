from main import TelemetryManager


def test_normal_cpu_is_online():
    manager = TelemetryManager()
    manager.add_snapshot(cpu=50, ram=40)
    assert manager.current_status == "ONLINE"


def test_high_cpu_is_warning():
    manager = TelemetryManager()
    manager.add_snapshot(cpu=90, ram=40)
    assert manager.current_status == "WARNING"