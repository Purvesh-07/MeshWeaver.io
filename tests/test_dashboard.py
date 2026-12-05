from meshweaver.dashboard import Dashboard


def test_dashboard_status():
    dashboard = Dashboard()

    dashboard.update_peers(5)
    dashboard.update_tasks(2, 10)

    status = dashboard.get_status()

    assert status["peer_count"] == 5
    assert status["active_tasks"] == 2
    assert status["completed_tasks"] == 10