import argparse
import json
import importlib
import numpy as np
from engine import market

PROJECTS = 'signal factors allocation risk policy agent'.split()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('project', choices=PROJECTS+['all'])
    parser.add_argument('--seed', type=int, default=17)
    parser.add_argument('--csv', help='24 columns of daily decimal returns without headers')
    parser.add_argument('--query')
    args = parser.parse_args()
    r = np.loadtxt(args.csv, delimiter=',') if args.csv else market(args.seed)
    if r.ndim != 2 or r.shape[1] != 24 or len(r) < 525 or not np.isfinite(r).all() or r.min() <= -1:
        parser.error('Expected at least 525 valid rows and 24 assets')
    output = {}
    for name in PROJECTS if args.project == 'all' else [args.project]:
        module = importlib.import_module(f'projects.{name}.model')
        output[name] = module.answer(args.query) if name == 'agent' and args.query else module.run(r)
    print(json.dumps(output, indent=2, allow_nan=False))


if __name__ == '__main__':
    main()
