import argparse

parser = argparse.ArgumentParser(
    description='this is dns reconnaissance tool'
)

parser.add_argument(
    '-d',
    '--domain',
    required=True,
    help='Target Domain'
)

parser.add_argument(
    '-r',
    '--record',
    default='A',
    choices=['A', 'AAAA', 'MX', 'NS', 'TXT', 'CNAME'],
    type=str,
    nargs='+',
    help='Target\'s Record'
)



args = parser.parse_args()
