import time
import matplotlib.pyplot as plt
from src.loader import GraphLoader
from src.algorithm import Kruskal
from src.time_of_day import TimeOfDay
import statistics


class KruskalBenchmark:
    """
    A class to benchmark the performance of Kruskal's algorithm
    across different graph sizes and times of the day.
    """

    def __init__(self, filepaths: list, times_of_day: list):
        self._filepaths = filepaths
        self._times_of_day = times_of_day
        self._results = {}

    def run_tests(self) -> dict:
        """
        Executes the benchmark tests.
        Returns a dictionary with results in format: {filepath: {time_of_day: time_ms}}
        """
        self._results = {filepath: {} for filepath in self._filepaths}

        for filepath in self._filepaths:
            # measure only the algorithm execution, file loading is outside the timer
            graph = GraphLoader.load_from_csv(filepath)
            solver = Kruskal(graph)

            for time_period in self._times_of_day:
                start_time = time.perf_counter()    # use monotonic timer with the biggest precision
                solver.find_mst(time_period)
                end_time = time.perf_counter()

                # convert to ms for precision
                duration_ms = (end_time - start_time) * 1000
                self._results[filepath][time_period.name] = duration_ms

        return self._results

    def plot_results(self, output_file: str = "kruskal_benchmark.png"):
        """
        Generates a simple bar chart with a logarithmic scale based on average execution times.
        """
        if not self._results:
            raise ValueError("No results to plot. Please run `run_tests()` first.")

        # extract file names for the X-axis labels
        file_names = [path.split('/')[-1].replace('.csv', '') for path in self._filepaths]

        # calculate the average time across all times of day for each city
        avg_times = []
        for file in self._filepaths:
            times = list(self._results[file].values())
            avg_times.append(statistics.mean(times))

        plt.figure(figsize=(8, 6))

        # create a simple bar chart
        bars = plt.bar(file_names, avg_times, color=['#4CAF50', '#FF9800', '#F44336'])

        # add numerical values on top of the bars for clarity
        for bar in bars:
            yval = bar.get_height()
            plt.text(bar.get_x() + bar.get_width()/2, yval, f'{yval:.1f} ms',
                     ha='center', va='bottom', fontsize=10)

        # titles and labels
        plt.title('Średni czas wykonania algorytmu Kruskala', fontsize=14)
        plt.xlabel('Zbiór danych (Rosnąca liczba skrzyżowań)', fontsize=12)
        plt.ylabel('Średni czas (ms) - SKALA LOGARYTMICZNA', fontsize=12)

        # enable logarithmic scale so small and large bars are both visible
        plt.yscale('log')

        plt.grid(axis='y', linestyle='--', alpha=0.6)

        plt.tight_layout()
        plt.savefig(output_file, dpi=300)
        print(f"Chart successfully saved as: {output_file}")


if __name__ == "__main__":
    files_to_test = [
        "data/city_small.csv",
        "data/city_mid.csv",
        "data/city_big.csv"
    ]
    periods_to_test = [
        TimeOfDay.RANO,
        TimeOfDay.POPOLUDNIE,
        TimeOfDay.WIECZOR,
        TimeOfDay.NOC
    ]

    benchmark = KruskalBenchmark(files_to_test, periods_to_test)

    benchmark.run_tests()
    benchmark.plot_results()
