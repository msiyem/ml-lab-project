"""Print the environment used for the run (saved into logs/ for the report)."""
import platform
import sys


def main():
    print("python  :", sys.version.split()[0])
    print("platform:", platform.platform())
    try:
        import torch

        print("torch   :", torch.__version__)
        print("cuda    :", torch.cuda.is_available())
        if torch.cuda.is_available():
            print("gpu     :", torch.cuda.get_device_name(0))
    except ImportError:
        print("torch   : NOT INSTALLED (run scripts/00_setup_env.sh)")


if __name__ == "__main__":
    main()
