"""Run the local server: python -m clearprice [--host HOST] [--port PORT]."""

import argparse
import os
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--data-dir", default=None, help="Custom data directory")
    args = parser.parse_args()

    project_root = Path(__file__).resolve().parents[1]
    if args.data_dir:
        os.environ["CLEARPRICE_DATA_DIR"] = str(Path(args.data_dir).resolve())
    elif args.port != 8765 and "CLEARPRICE_DATA_DIR" not in os.environ:
        os.environ["CLEARPRICE_DATA_DIR"] = str((project_root / f"data_{args.port}").resolve())

    import uvicorn
    uvicorn.run("clearprice.web:app", host=args.host, port=args.port)


if __name__ == "__main__":
    main()

