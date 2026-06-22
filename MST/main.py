from src.create_graph import generate_random_graph
import tomllib
from src.model import model

with open("config.toml", "rb") as f:
    config = tomllib.load(f)

n, edge_prob, weight_min, weight_max, seed = (
    config["graph"]["n"],
    config["graph"]["edge_prob"],
    config["graph"]["weight_min"],
    config["graph"]["weight_max"],
    config["graph"]["seed"],
)

V, E = generate_random_graph(**config["graph"])

value, pair_result = model(V,E)

if __name__ == "__main__":
    print(value, pair_result)



