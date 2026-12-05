from meshweaver.dashboard import show_dashboard

show_dashboard()

from meshweaver.dashboard import Dashboard


dashboard = Dashboard()

dashboard.update_peers(8)
dashboard.update_tasks(
    active=3,
    completed=25,
)

dashboard.render()