"""Check A3 exported pin tables against the paired eye firmware wiring contract."""
import csv
from pathlib import Path

root = Path(__file__).resolve().parents[1] / "procurement"


def pins(board):
    result = {}
    with (root / board / "Pins.csv").open(newline="") as f:
        for row in csv.DictReader(f):
            key = row["Ref"], int(row["Pin"])
            if key in result:
                raise SystemExit(f"Duplicate {board} {key}")
            result[key] = row["Net"]
    return result


def check(board, table, ref, start, nets):
    for pin, net in enumerate(nets.split(), start):
        actual = table.get((ref, pin))
        if actual != net:
            raise SystemExit(f"{board} {ref}.{pin} expected {net}, found {actual}")


power, control = pins("power"), pins("control")
check("power", power, "U2", 1, "VIN GND DISP3")
for name, table in (("control", control), ("power", power)):
    check(name, table, "P1", 1, "VM GND SYS5 GND DISP3")
check("control", control, "W1", 1, "GND CLK MOSI DC RST DISP3 GND CSL CSR")
# J1.15 through J1.20 correspond to GPIO9 through GPIO14 on the intended module.
check("control", control, "J1", 15, "DC CSL MOSI CLK RST CSR")
print("A3 eye pin tables match. Physical harness and voltages still require testing.")
