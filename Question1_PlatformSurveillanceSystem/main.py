import sys
import time
import schedule
from pssmodule import CreateLog

def ValidateArguments():

    if len(sys.argv) != 3:
        return False

    try:
        interval = int(sys.argv[1])
        if interval <= 0:
            return False
    except:
        return False

    return True


def main():

    if not ValidateArguments():
        return

    interval = int(sys.argv[1])
    directory = sys.argv[2]

    schedule.every(interval).minutes.do(CreateLog, directory)

    while True:
        try:
            schedule.run_pending()
            time.sleep(1)
        except KeyboardInterrupt:
            break
        except Exception:
            continue


if __name__ == "__main__":
    main()
