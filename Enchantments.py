import csv
from itertools import groupby
from itertools import combinations
from math import factorial, prod

# Zahlenformatierung
def value(number):
    return ("{:,}".format(number))

# Berechnung der Fakultät
def factorial(a):
    fac = 1
    for i in range(1, a + 1):
        fac = fac * i
    return fac

items = ["schaufel", "hacke", "spitzhacke", "axt", "schwert", "streitkolben", "speer", "helm", "schildkrötenpanzer", "brustplatte", "hose", "stiefel", "bogen", "armbrust", 
        "dreizack", "angel", "schere", "schild", "elytra", "feuerzeug", "karottenrute", "wirrpilzrute", "pinsel", "kompass", "Geschnitzter Kürbis", "kopf"]

# Auflistung der Item Enchantments
def enchants(x):
    if x.lower() == "schaufel" or x.lower() == "hacke" or x.lower() == "spitzhacke":
        enchants = [5, 4, 3, 1, 1]
    if x.lower() == "axt":
        enchants = [5, 4, 15, 3, 1, 1]
    if x.lower() == "schwert":
        enchants = [15, 3, 3, 3, 2, 2, 1, 1]
    if x.lower() == "streitkolben":
        enchants = [19, 3, 3, 2, 1, 1]
    if x.lower() == "speer":
        enchants = [5, 3, 3, 3, 2, 2, 1, 1]
    if x.lower() == "helm" or x.lower() == "schildkrötenpanzer":
        enchants = [16, 3, 3, 3, 1, 1, 1, 1]
    if x.lower() == "brustplatte":
        enchants = [16, 3, 3, 1, 1, 1]
    if x.lower() == "hose":
        enchants = [16, 3, 3, 3, 1, 1, 1]
    if x.lower() == "stiefel":
        enchants = [16, 5, 4, 3, 3, 3, 1, 1, 1]
    if x.lower() == "bogen":
        enchants = [2, 5, 3, 2, 1, 1]
    if x.lower() == "armbrust":
        enchants = [5, 3, 3, 1, 1]
    if x.lower() == "dreizack":
        enchants = [3, 3, 1, 5, 3, 1, 1]
    if x.lower() == "angel":
        enchants = [3, 3, 3, 1, 1]
    if x.lower() == "schere":
        enchants = [5, 3, 1, 1]
    if x.lower() == "schild" or x.lower() == "elytra" or x.lower() == "feuerzeug" or x.lower() == "karottenrute" or x.lower() == "wirrpilzrute" or x.lower() == "pinsel":
        enchants = [3, 1, 1]
    if x.lower() == "kopf":
        enchants = [1, 1]
    if x.lower() == "kompass" or x.lower() == "geschnitzter kürbis":
        enchants = [1]
    return enchants

def enchantments_n(item, n):
    enchantments = enchants(item)
    E = 0
    for indices in combinations(range(len(enchantments)), n):
        # Unverträglichkeit beim Dreizack:
        # Riptide (0) schließt Loyalty (1) und Channeling (2) aus
        if item == "dreizack" and 0 in indices and (1 in indices or 2 in indices):
            continue
        E += prod(enchantments[i] for i in indices)
    return factorial(n) * E

def total_enchantments():
    print("\nDie Zahlen in den Klammern geben die Anzahl der möglichen Enchantments ohne Beachtung der Reihenfolge an.")
    print("---------------------------------------------------------------------")
    for i in items:
        total = 0
        total_without_permutations = 0
        enchantments = enchants(i)
        print(f"Item: {"".join([s[0] if s[0].isupper() else s[1] for s in zip(i, i.title())])}\n")
        for n in range(1, len(enchantments) + 1):
            print((f"E{n} = {value(enchantments_n(i, n))} \t ({value((enchantments_n(i, n)) // factorial(n))})").expandtabs(22))
            total += enchantments_n(i, n)
            total_without_permutations += enchantments_n(i, n) // factorial(n)
        print(f"\nGesamtanzahl der möglichen Enchantments: {value(total)} ({value(total_without_permutations)})")
        print("---------------------------------------------------------------------")
    print()
    
total_enchantments()

items_sorted = sorted(
    items,
    key=lambda item: tuple(enchantments_n(item, n) for n in range(1, 10))
)

def export_csv(items):
    def key(item):
        return tuple(enchantments_n(item, n) for n in range(1, 10))

    def total(item):
        return sum(enchantments_n(item, n) for n in range(1, 10))

    items_sorted = sorted(items, key=total, reverse=True)

    with open("enchantments.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file, delimiter=";")
        writer.writerow(["Item"] + [f"E{n}" for n in range(1, 10)] + ["Gesamt"])

        for _, group in groupby(items_sorted, key=key):
            group = list(group)

            # Gestapelte Item-Namen
            names = [
                r"\textbf{"
                + "".join(s[0] if s[0].isupper() else s[1] for s in zip(item, item.title()))
                + "}"
                for item in group
            ]
            item_cell = r"\makecell[c]{" + r"\\[-1pt]".join(names) + "}"

            total_val = 0
            unique_total = 0
            values = []

            for n in range(1, 10):
                count = enchantments_n(group[0], n)

                if count == 0:
                    values.append("--")
                else:
                    unique_com = count // factorial(n)
                    unique_total += unique_com
                    total_val += count

                    cell = (
                        r"\makecell[c]{"
                        + rf"{count:,}".replace(",", ".")
                        + r"\\"
                        + rf"({unique_com:,})".replace(",", ".")
                        + "}"
                    )
                    values.append(cell)

            # Gesamt-Spalte
            if total_val == 0:
                total_cell = "--"
            else:
                total_cell = (
                    r"\makecell[c]{"
                    + rf"\textbf{{{total_val:,}}}".replace(",", ".")
                    + r"\\"
                    + rf"({unique_total:,})".replace(",", ".")
                    + "}"
                )

            writer.writerow([item_cell] + values + [total_cell])

export_csv(items)
