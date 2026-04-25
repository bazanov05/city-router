from csv import DictReader
from src.graph import Graph


class GraphLoader:
    @staticmethod
    def load_from_csv(filepath: str):
        try:
            with open(filepath, 'r', encoding="utf-8") as file_handle:
                reader = DictReader(file_handle)
                new_graph = Graph()
                for row in reader:
                    try:
                        node_v = int(row["od"])
                        node_u = int(row["do"])
                        weights = {
                            "odleglosc": float(row["odleglosc"]),
                            "czas_rano": float(row["czas_rano"]),
                            "czas_popoludnie": float(row["czas_popoludnie"]),
                            "czas_wieczor": float(row["czas_wieczor"])
                        }
                        new_graph.add_edge(node1_id=node_v, node2_id=node_u, weights=weights)
                    except (ValueError, KeyError) as e:
                        print(f"Skiping the row due to error: {e}")
                        continue
                return new_graph
        except FileNotFoundError:
            raise FileNotFoundError("File was not found - please check the path")
        except IsADirectoryError:
            raise IsADirectoryError("You are trying to open the dir - not file")
        except PermissionError:
            raise PermissionError("You do not have rights to open this file")
        except Exception as e:
            raise e
