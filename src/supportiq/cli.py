"""Command line entry point: `supportiq <command>`."""

import argparse


def main() -> None:
    parser = argparse.ArgumentParser(prog="supportiq", description="SupportIQ RAG pipeline")
    commands = parser.add_subparsers(dest="command", required=True)

    commands.add_parser("ingest", help="rebuild the vector store from data/learnhub")
    commands.add_parser("chat", help="open the chat UI")
    commands.add_parser("dashboard", help="open the evaluation dashboard")
    commands.add_parser("config", help="print the current settings and the index they were built with")

    evaluate = commands.add_parser("eval", help="run evaluation from the terminal")
    which = evaluate.add_mutually_exclusive_group(required=True)
    which.add_argument("--test", type=int, metavar="N", help="evaluate one test question in detail")
    which.add_argument("--retrieval", action="store_true", help="run the full retrieval suite and save it")
    which.add_argument("--answers", action="store_true", help="run the full answer suite and save it")

    args = parser.parse_args()

    # Imports are local so `supportiq --help` stays fast and needs no API key.
    if args.command == "ingest":
        from supportiq.ingest.indexer import run_ingest

        run_ingest()
    elif args.command == "chat":
        from supportiq.ui.chat_app import main as chat

        chat()
    elif args.command == "dashboard":
        from supportiq.ui.eval_dashboard import main as dashboard

        dashboard()
    elif args.command == "config":
        import json

        from supportiq import config
        from supportiq.ingest.indexer import read_manifest

        print(json.dumps({"settings": config.snapshot(), "index": read_manifest()}, indent=2))
    elif args.command == "eval":
        from supportiq.evaluation import runner

        if args.test is not None:
            runner.run_single(args.test)
        else:
            suite = runner.run_retrieval_suite if args.retrieval else runner.run_answer_suite
            run = suite(lambda value, count: print(f"\r{count} tests ({value:.0%})", end="", flush=True))
            print()
            for name, value in run["averages"].items():
                print(f"{name}: {value:.4f}")
            print(f"Saved to {run['saved_to']}")


if __name__ == "__main__":
    main()
