"""Command-line entry point for the battery experiment."""
import json
import sys
from battery.model import compare, compile_world, load, main, normal, partition, require, validate

if __name__ == "__main__":
    try:
        print(json.dumps(main(sys.argv[1:]), sort_keys=True, indent=2))
    except (ValueError, OSError, TypeError, KeyError, IndexError) as err:
        print(json.dumps({"error": str(err)}), file=sys.stderr)
        sys.exit(1)
