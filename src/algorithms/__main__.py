import typer
import time
from src.algorithms.recursion import (
    fibonacci_iterative,
    fibonacci_recursive,
)
from src.algorithms.sorting import bubble_sort, merge_sort
from src.algorithms.structures import Stack
from src.algorithms.generators import (
    generate_random,
    generate_sorted,
    generate_reversed,
    generate_nearly_sorted,
    generate_duplicates,
)
from src.algorithms.benchmark import run_benchmark, save_results

app = typer.Typer(
    name="algorithmic-mini-package",
    help="Алгоритмический мини-пакет для лабораторной работы №4.",
    add_completion=False,
)


@app.callback(invoke_without_command=True)
def main(ctx: typer.Context) -> None:
    """Главное меню алгоритмического мини-пакета."""
    if ctx.invoked_subcommand is None:
        typer.secho(
            "АЛГОРИТМИЧЕСКИЙ МИНИ-ПАКЕТ",
            fg=typer.colors.GREEN,
            bold=True,
        )
        typer.echo("Доступные разделы:")
        typer.echo("1. Рекуррентные алгоритмы (Fibonacci)")
        typer.echo("2. Алгоритмы сортировки")
        typer.echo("3. Структуры данных (Stack)")
        typer.echo("4. Генераторы тестовых наборов")
        typer.echo("5. Benchmark")
        typer.secho(
            "Пакет успешно запущен!",
            fg=typer.colors.GREEN,
        )


@app.command()
def fibonacci(
    n: int = typer.Argument(
        ...,
        help="Порядковый номер числа Фибоначчи.",
        min=0,
    ),
    method: str = typer.Option(
        "both",
        "--method",
        "-m",
        help="Способ вычисления: iterative, recursive или both.",
    ),
) -> None:
    """Вычисляет n-е число Фибоначчи."""
    methods = ("iterative", "recursive", "both")
    if method not in methods:
        raise typer.BadParameter("Допустимые значения: iterative, recursive, both.")
    if method in ("recursive", "both") and n > 35:
        raise typer.BadParameter("Для наивной рекурсии n не должно превышать 35.")
    typer.secho(
        f"Число Фибоначчи для n = {n}",
        fg=typer.colors.GREEN,
        bold=True,
    )
    if method in ("iterative", "both"):
        start = time.perf_counter()
        result = fibonacci_iterative(n)
        elapsed = time.perf_counter() - start
        typer.secho(
            f"Итеративный результат: {result}",
            fg=typer.colors.CYAN,
        )
        typer.echo(f"Время выполнения: {elapsed:.8f} секунд")
    if method in ("recursive", "both"):
        start = time.perf_counter()
        result = fibonacci_recursive(n)
        elapsed = time.perf_counter() - start
        typer.secho(
            f"Рекурсивный результат: {result}",
            fg=typer.colors.YELLOW,
        )
        typer.echo(f"Время выполнения: {elapsed:.8f} секунд")


@app.command()
def sort(
    values: list[int] = typer.Argument(
        ...,
        help="Список целых чисел для сортировки.",
    ),
    method: str = typer.Option(
        "both",
        "--method",
        "-m",
        help="Алгоритм: bubble, merge или both.",
    ),
) -> None:
    """Сортирует список выбранным алгоритмом."""
    methods = ("bubble", "merge", "both")
    if method not in methods:
        raise typer.BadParameter("Допустимые значения: bubble, merge, both.")
    typer.secho(
        "СОРТИРОВКА СПИСКА",
        fg=typer.colors.GREEN,
        bold=True,
    )
    typer.echo(f"Исходный список: {values}")
    if method in ("bubble", "both"):
        start = time.perf_counter()
        result = bubble_sort(values)
        elapsed = time.perf_counter() - start
        typer.secho(
            f"Bubble Sort: {result}",
            fg=typer.colors.CYAN,
        )
        typer.echo(f"Время выполнения: {elapsed:.8f} секунд")
    if method in ("merge", "both"):
        start = time.perf_counter()
        result = merge_sort(values)
        elapsed = time.perf_counter() - start
        typer.secho(
            f"Merge Sort: {result}",
            fg=typer.colors.YELLOW,
        )
        typer.echo(f"Время выполнения: {elapsed:.8f} секунд")


@app.command()
def stack(
    values: list[int] = typer.Argument(
        [],
        help="Начальные элементы стека.",
    ),
) -> None:
    """Демонстрирует работу структуры данных Stack."""
    data_stack = Stack[int]()
    typer.secho(
        "СТРУКТУРА ДАННЫХ: STACK",
        fg=typer.colors.GREEN,
        bold=True,
    )
    for value in values:
        data_stack.push(value)
    typer.echo(f"Добавленные элементы: {values}")
    typer.echo(f"Количество элементов: {len(data_stack)}")
    typer.echo(f"Стек не пустой: {bool(data_stack)}")
    if data_stack:
        typer.secho(
            f"Верхний элемент: {data_stack.peek()}",
            fg=typer.colors.CYAN,
        )
        removed = data_stack.pop()
        typer.echo(f"Извлечённый элемент: {removed}")
        typer.echo(f"Элементов осталось: {len(data_stack)}")
    else:
        typer.echo("Стек пуст")


@app.command()
def generate(
    size: int = typer.Argument(
        ...,
        min=0,
        help="Количество элементов в наборе.",
    ),
    kind: str = typer.Option(
        "random",
        "--kind",
        "-k",
        help="Тип набора: random, sorted, reversed, nearly, duplicates.",
    ),
    seed: int = typer.Option(
        42,
        "--seed",
        "-s",
        help="Seed для воспроизводимости.",
    ),
    min_value: int = typer.Option(
        -1000,
        "--min-value",
        help="Минимальное значение.",
    ),
    max_value: int = typer.Option(
        1000,
        "--max-value",
        help="Максимальное значение.",
    ),
) -> None:
    """Генерирует тестовый набор чисел."""
    generators = {
        "random": generate_random,
        "sorted": generate_sorted,
        "reversed": generate_reversed,
        "nearly": generate_nearly_sorted,
        "duplicates": generate_duplicates,
    }
    if kind not in generators:
        raise typer.BadParameter(
            "Допустимые типы: random, sorted, reversed, nearly, duplicates."
        )
    try:
        values = generators[kind](
            size=size,
            min_value=min_value,
            max_value=max_value,
            seed=seed,
        )
    except (TypeError, ValueError) as error:
        raise typer.BadParameter(str(error)) from error
    typer.secho(
        "ГЕНЕРАТОР ТЕСТОВЫХ НАБОРОВ",
        fg=typer.colors.GREEN,
        bold=True,
    )
    typer.echo(f"Тип набора: {kind}")
    typer.echo(f"Количество элементов: {size}")
    typer.echo(f"Seed: {seed}")
    typer.echo(f"Диапазон: [{min_value}, {max_value}]")
    typer.secho(
        f"Результат: {values}",
        fg=typer.colors.CYAN,
    )


@app.command()
def benchmark(
    sizes: str = typer.Option(
        "100,1000,10000",
        "--sizes",
        help="Размеры наборов через запятую.",
    ),
    repeats: int = typer.Option(
        5,
        "--repeats",
        "-r",
        min=1,
        help="Количество повторений эксперимента.",
    ),
    seed: int = typer.Option(
        42,
        "--seed",
        "-s",
        help="Seed генерации данных.",
    ),
    output: str = typer.Option(
        "results/benchmark.csv",
        "--output",
        "-o",
        help="Путь сохранения CSV-отчёта.",
    ),
) -> None:
    """Сравнивает производительность алгоритмов сортировки."""
    try:
        parsed_sizes = [int(value.strip()) for value in sizes.split(",")]
        if not parsed_sizes:
            raise ValueError("Необходимо указать хотя бы один размер")
        results = run_benchmark(
            sizes=parsed_sizes,
            repeats=repeats,
            seed=seed,
        )
        output_path = save_results(
            results,
            filename=output,
        )
    except (ValueError, TypeError) as error:
        raise typer.BadParameter(str(error)) from error
    typer.secho(
        "РЕЗУЛЬТАТЫ BENCHMARK",
        fg=typer.colors.GREEN,
        bold=True,
    )
    for result in results:
        typer.echo(f"Алгоритм: {result['algorithm']}")
        typer.echo(f"Тип данных: {result['generator']}")
        typer.echo(f"Размер: {result['size']}")
        typer.echo(f"Среднее время: {result['mean_seconds']:.8f} секунд")
    typer.secho(
        f"Результаты сохранены: {output_path}",
        fg=typer.colors.GREEN,
        bold=True,
    )


if __name__ == "__main__":
    app()
