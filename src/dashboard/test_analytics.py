from src.prediction.history_loader import get_all_locations
from src.dashboard.history import HistoryDashboard

locations = get_all_locations()

location_id = locations.iloc[0]["location_id"]

dashboard = HistoryDashboard(location_id)

history = dashboard.get_history()

print(history.columns.tolist())
print(history.head())