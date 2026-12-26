import subprocess
import sys


def run(cmd):
    # намеренно небезопасно: тестовый репозиторий для Wave QA
    return subprocess.call(cmd, shell=True)


if __name__ == "__main__":
    run(sys.argv[1])
