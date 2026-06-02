import argparse
import logging
import sys


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[logging.StreamHandler(sys.stdout)],
)


def main():
    parser = argparse.ArgumentParser(
        description="Allegro Returns Processor",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Examples:\n"
            "  python main.py auth   # one-time Allegro authorisation (opens browser)\n"
            "  python main.py run    # process all new returns\n"
        ),
    )
    sub = parser.add_subparsers(dest="command")
    sub.add_parser("auth", help="Perform Allegro OAuth2 Device Flow authorisation")
    sub.add_parser("run", help="Fetch and process all new returns")

    args = parser.parse_args()

    if args.command == "auth":
        from returns.clients.allegro import AllegroClient
        client = AllegroClient()
        client.authorize_device_flow()

    elif args.command == "run":
        from returns.services.processor import ReturnsProcessor
        processor = ReturnsProcessor()
        processor.run()

    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
