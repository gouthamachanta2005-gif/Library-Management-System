"""Command-line argument and exception-handling example from the lab syllabus."""
import argparse


def main():
    parser = argparse.ArgumentParser(description="Create a library member record")
    parser.add_argument("--student-id", required=True, help="Student/member ID")
    parser.add_argument("--name", required=True, help="Member name")
    parser.add_argument("--marks", type=float, required=True, help="Example numeric field")
    args = parser.parse_args()

    try:
        if args.marks < 0 or args.marks > 100:
            raise ValueError("Marks must be between 0 and 100.")
        print(f"Record created: ID={args.student_id}, Name={args.name}, Marks={args.marks}")
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
