import random
import math
from collections import Counter
from typing import TypeVar


class Data:
    __slots__ = (
        "cpu_cores",
        "cpu_freq",
        "ram_amount",
        "ram_freq",
        "vram_amount",
        "ssd_volume",
        "battery",
        "screen_inches",
        "screen_resolution",
        "screen_fps",
    )

    def __init__(
            self,
            cpu_cores: int,
            cpu_freq: int,
            ram_amount: int,
            ram_freq: int,
            vram_amount: int,
            ssd_volume: int,
            battery: int,
            screen_inches: int,
            screen_resolution: int,
            screen_fps: int,
    ) -> None:
        self.cpu_cores = cpu_cores
        self.cpu_freq = cpu_freq
        self.ram_amount = ram_amount
        self.ram_freq = ram_freq
        self.vram_amount = vram_amount
        self.ssd_volume = ssd_volume
        self.battery = battery
        self.screen_inches = screen_inches
        self.screen_resolution = screen_resolution
        self.screen_fps = screen_fps

    def to_list(self) -> list[int]:
        return [
            self.cpu_cores,
            self.cpu_freq,
            self.ram_amount,
            self.ram_freq,
            self.vram_amount,
            self.ssd_volume,
            self.battery,
            self.screen_inches,
            self.screen_resolution,
            self.screen_fps,
        ]


DataRanges = list[tuple[list[int], list[float]]]


def make_choices(data: list[Data]) -> DataRanges:
    cpu_cores_counts = Counter([d.cpu_cores for d in data])
    cpu_freq_counts = Counter([d.cpu_freq for d in data])
    ram_amount_counts = Counter([d.ram_amount for d in data])
    ram_freq_counts = Counter([d.ram_freq for d in data])
    vram_amount_counts = Counter([d.vram_amount for d in data])
    ssd_volume_counts = Counter([d.ssd_volume for d in data])
    battery_counts = Counter([d.battery for d in data])
    screen_inches_counts = Counter([d.screen_inches for d in data])
    screen_resolution_counts = Counter([d.screen_resolution for d in data])
    screen_fps_counts = Counter([d.screen_fps for d in data])

    cpu_cores_weights = {val: cnt / cpu_cores_counts.total() for val, cnt in cpu_cores_counts.items()}
    cpu_freq_weights = {val: cnt / cpu_freq_counts.total() for val, cnt in cpu_freq_counts.items()}
    ram_amount_weights = {val: cnt / ram_amount_counts.total() for val, cnt in ram_amount_counts.items()}
    ram_freq_weights = {val: cnt / ram_freq_counts.total() for val, cnt in ram_freq_counts.items()}
    vram_amount_weights = {val: cnt / vram_amount_counts.total() for val, cnt in vram_amount_counts.items()}
    ssd_volume_weights = {val: cnt / ssd_volume_counts.total() for val, cnt in ssd_volume_counts.items()}
    battery_weights = {val: cnt / battery_counts.total() for val, cnt in battery_counts.items()}
    screen_inches_weights = {val: cnt / screen_inches_counts.total() for val, cnt in screen_inches_counts.items()}
    screen_resolution_weights = {val: cnt / screen_resolution_counts.total() for val, cnt in screen_resolution_counts.items()}
    screen_fps_weights = {val: cnt / screen_fps_counts.total() for val, cnt in screen_fps_counts.items()}

    results = []

    for weights in (
            cpu_cores_weights,
            cpu_freq_weights,
            ram_amount_weights,
            ram_freq_weights,
            vram_amount_weights,
            ssd_volume_weights,
            battery_weights,
            screen_inches_weights,
            screen_resolution_weights,
            screen_fps_weights,
    ):
        results.append(([], []))
        for val, freq in weights.items():
            results[-1][0].append(val)
            results[-1][1].append(freq)

    return results


def gen_data(ranges: DataRanges, num: int) -> list[Data]:
    result = []
    for _ in range(num):
        result.append(Data(
            cpu_cores=random.choices(*ranges[0])[0],
            cpu_freq=random.choices(*ranges[1])[0],
            ram_amount=random.choices(*ranges[2])[0],
            ram_freq=random.choices(*ranges[3])[0],
            vram_amount=random.choices(*ranges[4])[0],
            ssd_volume=random.choices(*ranges[5])[0],
            battery=random.choices(*ranges[6])[0],
            screen_inches=random.choices(*ranges[7])[0],
            screen_resolution=random.choices(*ranges[8])[0],
            screen_fps=random.choices(*ranges[9])[0],
        ))

    return result


data_0_500_ranges = make_choices([
    Data(4, 3000, 16, 4800, 0, 512, 41, 156, 1080, 60),
    Data(6, 900, 16, 3200, 0, 512, 40, 156, 1080, 60),
    Data(4, 2600, 16, 3200, 0, 512, 60, 156, 1080, 60),
    Data(6, 900, 8, 4800, 0, 512, 45, 156, 1080, 60),
    Data(2, 2400, 8, 5500, 0, 512, 50, 156, 1080, 60),
    Data(4, 2800, 16, 5500, 0, 512, 44, 156, 1080, 60),
    Data(4, 3000, 8, 4800, 0, 512, 40, 156, 1080, 60),
    Data(6, 900, 4, 3200, 0, 512, 40, 156, 1080, 60),
    Data(2, 1100, 8, 2933, 0, 256, 45, 156, 1080, 60),
    Data(4, 2400, 8, 5500, 0, 512, 41, 156, 1080, 60),
])

data_500_1000_ranges = make_choices([
    Data(8, 1800, 12, 4800, 6, 512, 45, 156, 1080, 60),
    Data(8, 1800, 12, 4800, 4, 512, 50, 156, 1080, 60),
    Data(8, 1800, 12, 4800, 6, 1024, 45, 156, 1080, 60),
    Data(8, 1800, 24, 4800, 4, 1024, 50, 156, 1080, 60),
    Data(6, 3300, 16, 4800, 4, 512, 45, 156, 1080, 60),
    Data(6, 3300, 16, 4800, 6, 1024, 50, 156, 1080, 60),
    Data(6, 3300, 16, 4800, 6, 512, 60, 156, 1080, 60),
    Data(4, 3200, 12, 4800, 6, 512, 50, 156, 1080, 60),
    Data(4, 3200, 24, 4800, 6, 512, 60, 156, 1080, 60),
    Data(10, 900, 16, 3200, 0, 1024, 55, 156, 1080, 60),
])

data_1000_1500_ranges = make_choices([
    Data(4, 3300, 16, 4800, 8, 512, 76, 156, 1080, 60),
    Data(8, 3200, 8, 4800, 8, 1024, 65, 156, 1080, 60),
    Data(10, 1800, 16, 4800, 8, 512, 76, 156, 1080, 60),
    Data(10, 1800, 24, 4800, 8, 512, 75, 156, 1080, 144),
    Data(10, 1800, 32, 4800, 8, 1024, 65, 156, 1080, 144),
    Data(6, 3550, 16, 4800, 6, 1024, 70, 156, 1080, 144),
    Data(8, 3800, 16, 5600, 8, 512, 60, 156, 1080, 165),
    Data(6, 3300, 16, 4800, 6, 512, 65, 156, 1080, 144),
    Data(6, 3300, 16, 4800, 6, 512, 60, 156, 1080, 144),
    Data(6, 3300, 16, 4800, 0, 1024, 50, 156, 1080, 144),
])

data_1500_inf_ranges = make_choices([
    Data(20, 1800, 16, 5600, 12, 1024, 80, 160, 1600, 240),
    Data(32, 1800, 32, 5600, 12, 1024, 80, 160, 1600, 240),
    Data(32, 2100, 32, 5600, 12, 2048, 100, 160, 1600, 240),
    Data(24, 2100, 64, 6400, 12, 2048, 75, 160, 1600, 240),
    Data(16, 1600, 32, 5600, 8, 1024, 90, 160, 1200, 165),
    Data(20, 1800, 32, 5600, 12, 2048, 100, 180, 1600, 240),
    Data(20, 1800, 32, 5600, 12, 1024, 85, 180, 1600, 240),
    Data(10, 1800, 16, 5600, 8, 1024, 85, 160, 1200, 165),
    Data(24, 2100, 32, 6400, 12, 1024, 90, 160, 1600, 240),
    Data(24, 2100, 64, 6400, 24, 2048, 120, 160, 1600, 240),
])


def normalize(data: list[list[float]]) -> list[list[float]]:
    dim = len(data[0])
    mins = [min(row[i] for row in data) for i in range(dim)]
    maxs = [max(row[i] for row in data) for i in range(dim)]

    norm_data = []
    for row in data:
        norm_row = []
        for i in range(dim):
            if maxs[i] == mins[i]:
                norm_row.append(0)
            else:
                norm_row.append((row[i] - mins[i]) / (maxs[i] - mins[i]))
        norm_data.append(norm_row)
    return norm_data


class Kohonen:
    def __init__(self, input_dim: int, width: int, height: int, learning_rate: float=0.5):
        self.width = width
        self.height = height
        self.lr = learning_rate

        self.weights = [
            [
                [
                    random.random()
                    for _ in range(input_dim)
                ]
                for _ in range(height)
            ]
            for _ in range(width)
        ]

    @staticmethod
    def distance(v1s: list[float], v2s: list[float]):
        return math.sqrt(
            sum(
                (v1 - v2) ** 2
                for v1, v2 in zip(v1s, v2s)
            )
        )

    def winner(self, x: list[float]) -> tuple[int, int]:
        min_dist = float("inf")
        winner = 0, 0
        for i in range(self.width):
            for j in range(self.height):
                dist = self.distance(x, self.weights[i][j])
                if dist < min_dist:
                    min_dist = dist
                    winner = i, j
        return winner

    def train_wta(self, data, epochs):
        random.shuffle(data)

        for _ in range(epochs):
            for x in data:
                i, j = self.winner(x)
                for k in range(len(x)):
                    self.weights[i][j][k] += self.lr * (x[k] - self.weights[i][j][k])

    def train_kohonen(self, data: list[list[float]], epochs: int, radius: int) -> None:
        random.shuffle(data)

        for epoch in range(epochs):
            for x in data:
                wi, wj = self.winner(x)

                left = max(wi - radius, 0)
                right = min(wi + radius, self.width)
                bottom = max(wj - radius, 0)
                top = min(wj + radius, self.height)

                for i in range(left, right):
                    for j in range(bottom, top):
                        for k in range(len(x)):
                            self.weights[i][j][k] += self.lr * (x[k] - self.weights[i][j][k])

            self.lr *= 0.9


def classification_error(koh: Kohonen, data: list[list[float]], true_labels: list[int]) -> float:
    neuron_class = {}

    for idx, x in enumerate(data):
        w = koh.winner(x)
        if w not in neuron_class:
            neuron_class[w] = []
        neuron_class[w].append(true_labels[idx])

    neuron_majority = {}
    for w, cls_list in neuron_class.items():
        neuron_majority[w] = max(set(cls_list), key=cls_list.count)

    errors = 0
    for idx, x in enumerate(data):
        w = koh.winner(x)
        if neuron_majority[w] != true_labels[idx]:
            errors += 1

    return errors / len(data)


T = TypeVar("T")


def split_dataset(dataset: list[T], train_size: float) -> tuple[list[T], list[T]]:
    dataset_len = len(dataset)
    dataset_train = dataset[:int(dataset_len * train_size)]
    dataset_test = dataset[int(dataset_len * train_size):]
    return dataset_train, dataset_test


def make_data(per_class: int = 10) -> tuple[list[list[float]], list[int]]:
    X = (
            gen_data(data_0_500_ranges, per_class)
            + gen_data(data_500_1000_ranges, per_class)
            + gen_data(data_1000_1500_ranges, per_class)
            + gen_data(data_1500_inf_ranges, per_class)
    )
    X = [d.to_list() for d in X]
    labels = [0] * per_class + [1] * per_class + [2] * per_class + [3] * per_class
    return normalize(X), labels


def main() -> None:
    epochs = 300
    default_lr = 0.5
    features = 10
    classes = 4
    map_size = classes * 2

    train_data, _ = make_data(15)
    test_data, test_labels = make_data(100)

    print("Training WTA...")
    koh_wta = Kohonen(features, map_size, map_size, learning_rate=default_lr)
    koh_wta.train_wta(train_data, epochs=epochs)
    error_wta = classification_error(koh_wta, test_data, test_labels)

    print("Training kohonen (neighbourhood)...")
    koh_koh = Kohonen(features, map_size, map_size, learning_rate=default_lr)
    koh_koh.train_kohonen(train_data, epochs=epochs, radius=2)
    error_koh = classification_error(koh_koh, test_data, test_labels)

    print()
    print(f"WTA Error: {error_wta:.3f}")
    print(f"Kohonen Error: {error_koh:.3f}")

    print()
    print("Learning rate:")
    for lr in [0.05, 0.1, 0.3, 0.5, 0.8, 1.0, 1.3, 1.5]:
        koh = Kohonen(features, map_size, map_size, learning_rate=lr)
        koh.train_kohonen(train_data, epochs=100, radius=2)
        err = classification_error(koh, test_data, test_labels)
        print(f"LR = {lr} -> Error = {err:.3f}")

    print()
    print("Dataset size:")

    for size in [1, 2, 3, 10, 15, 20, 30, 50]:
        train_data, _ = make_data(size)
        test_data, test_labels = make_data(100)

        koh = Kohonen(features, map_size, map_size, learning_rate=default_lr)
        koh.train_kohonen(train_data, epochs=epochs, radius=2)

        err = classification_error(koh, test_data, test_labels)
        print(f"Size = {size} -> Error = {err:.5f}")


if __name__ == "__main__":
    main()
