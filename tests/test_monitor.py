from src.linux_monitor.monitor import (
    get_system_info,
    get_cpu_usage,
    get_memory_usage,
    get_disk_usage,
    get_network_stats,
    get_health_report,
)


def test_system_info():
    info = get_system_info()
    assert "hostname" in info
    assert "os" in info
    assert "os_release" in info


def test_cpu_usage():
    cpu = get_cpu_usage()
    assert isinstance(cpu, (int, float))
    assert 0 <= cpu <= 100


def test_memory_usage():
    memory = get_memory_usage()
    assert memory["total_gb"] > 0
    assert 0 <= memory["percent"] <= 100


def test_disk_usage():
    disk = get_disk_usage()
    assert disk["total_gb"] > 0
    assert 0 <= disk["percent"] <= 100


def test_network_stats():
    network = get_network_stats()
    assert network["bytes_sent"] >= 0
    assert network["bytes_received"] >= 0


def test_health_report():
    report = get_health_report()
    assert "system" in report
    assert "cpu_usage" in report
    assert "memory" in report
    assert "disk" in report
    assert "network" in report
