########################################################
# Task A10_T3
# Developer Seyedalireza hedayati
# Date 2026-12-05
########################################################
import sys


def bubbleSort(PValues: list[int], PAsc: bool = True) -> None:
  n = len(PValues)
  for j in range(n):
    for i in range(n - j - 1):
      if PAsc:
        if PValues[i] > PValues[i + 1]:
          temp = PValues[i]
          PValues[i] = PValues[i + 1]
          PValues[i + 1] = temp
      else:
        if PValues[i] < PValues[i + 1]:
          temp = PValues[i]
          PValues[i] = PValues[i + 1]
          PValues[i + 1] = temp
  return None


def main():
  print("Program starting.")
  if len(sys.argv) == 2:
    file = sys.argv[1]
  else:
    file = input("Insert filename: ")
  values = []
  filehandler = open(file)
  for line in filehandler:
    line = line.strip()
    if line != "":
      values.append(int(line))
  filehandler.close()

  increased = values.copy()
  bubbleSort(increased)
  decreased = values.copy()
  bubbleSort(decreased, False)

  print(f"Raw '{file}' -> {', '.join(str(v) for v in values)}")
  print(f"Ascending '{file}' -> {', '.join(str(v) for v in increased)}")
  print(f"Descending '{file}' -> {', '.join(str(v) for v in decreased)}")


if __name__ == "__main__":
  main()