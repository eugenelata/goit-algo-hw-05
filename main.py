from algorithms.boyer_moore_search import boyer_moore_search
from algorithms.kmp_search import kmp_search
from algorithms.rabin_karp_search import rabin_karp_search

from utils.file_reader import read_text
from utils.timer import measure_algorithm


def run_tests():

    text1 = read_text("article1.txt")
    text2 = read_text("article2.txt")

    test_data = {

        "Стаття 1": {
            "text": text1,
            "existing": "алгоритм",
            "fake": "вигаданий_підрядок_12345"
        },

        "Стаття 2": {
            "text": text2,
            "existing": "даних",
            "fake": "вигаданий_підрядок_12345"
        }
    }

    algorithms = {

        "Боєра-Мура": boyer_moore_search,

        "Кнута-Морріса-Пратта": kmp_search,

        "Рабіна-Карпа": rabin_karp_search
    }

    all_results = []

    for article_name, data in test_data.items():

        print(f"\n{article_name}")
        print("-" * 60)

        for pattern_type, pattern in [

            ("Існуючий підрядок", data["existing"]),
            ("Вигаданий підрядок", data["fake"])

        ]:

            print(f"\n{pattern_type}: {pattern}")

            pattern_results = []

            for algorithm_name, algorithm in algorithms.items():

                search_result = algorithm(
                    data["text"],
                    pattern
                )

                execution_time = measure_algorithm(
                    algorithm,
                    data["text"],
                    pattern
                )

                pattern_results.append(
                    (algorithm_name, execution_time)
                )

                print(
                    f"{algorithm_name:25} | "
                    f"час: {execution_time:.8f} сек | "
                    f"позиція: {search_result}"
                )

                all_results.append({

                    "algorithm": algorithm_name,
                    "time": execution_time
                })

            fastest = min(
                pattern_results,
                key=lambda item: item[1]
            )

            print(f"Найшвидший: {fastest[0]}")

    print("\nЗагальний результат")
    print("-" * 60)

    average_results = {}

    for result in all_results:

        algorithm = result["algorithm"]

        if algorithm not in average_results:
            average_results[algorithm] = []

        average_results[algorithm].append(
            result["time"]
        )

    for algorithm, times in average_results.items():

        average_time = sum(times) / len(times)

        print(
            f"{algorithm:25} | "
            f"середній час: {average_time:.8f} сек"
        )


if __name__ == "__main__":
    run_tests()