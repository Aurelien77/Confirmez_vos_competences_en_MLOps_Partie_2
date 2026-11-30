import cProfile
import pstats
from fastapi.testclient import TestClient
from api.backend.main import app

client = TestClient(app)

def run_predictions():
    # Simule 50 appels
    for i in range(50):
        client.post("/predict", json={"client_id": 100001}, 
                    headers={"Authorization": "Bearer TON_TOKEN_ICI"})

# Profiling
cProfile.run("run_predictions()", "profile_output.prof")

# Affichage des résultats
stats = pstats.Stats("profile_output.prof")
stats.sort_stats("cumulative")
stats.print_stats(20)  # Top 20 fonctions les plus lentes