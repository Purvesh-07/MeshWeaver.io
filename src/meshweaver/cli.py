import argparse


def build_parser():

    parser = argparse.ArgumentParser(
        prog="meshweaver",
        description="MeshWeaver CLI",
    )

    subparsers = parser.add_subparsers(
        dest="command"
    )

    subparsers.add_parser(
        "start",
        help="start a node",
    )

    subparsers.add_parser(
        "submit",
        help="submit a task",
    )

    subparsers.add_parser(
        "status",
        help="show mesh status",
    )

    return parser


def main():

    parser = build_parser()

    args = parser.parse_args()

    if args.command == "start":
        print("starting node")

    elif args.command == "submit":
        print("submitting task")

    elif args.command == "status":
        print("showing status")

    else:
        parser.print_help()

import argparse


def start_node():
    print("Starting MeshWeaver node...")
    print("Node status: RUNNING")


def submit_task(task_name):
    print(f"Submitting task: {task_name}")
    print("Task accepted")


def main():
    parser = argparse.ArgumentParser(
        prog="meshweaver",
        description="MeshWeaver command line interface",
    )

    subparsers = parser.add_subparsers(dest="command")

    start_parser = subparsers.add_parser(
        "start",
        help="Start a MeshWeaver node",
    )

    submit_parser = subparsers.add_parser(
        "submit",
        help="Submit a task",
    )

    submit_parser.add_argument(
        "task",
        help="Task name",
    )

    args = parser.parse_args()

    if args.command == "start":
        start_node()

    elif args.command == "submit":
        submit_task(args.task)

    else:
        parser.print_help()


if __name__ == "__main__":
    main()