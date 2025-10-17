import requests
import argparse
import json
from datetime import datetime

# http://web.archive.org/cdx/search/cdx?url=archive.org&output=json&limit=3

# Create argument parser
parser = argparse.ArgumentParser(description="Greet users with customizable messages")

# Add positional argument
parser.add_argument("-url", required=True, help="Url")
parser.add_argument("-mt", "--matchtype", default="exact", choices=['exact', 'prefix', 'host', 'domain'],
                   help="matchType=exact (default if omitted) will return results matching exactly archive.org/about/\n"
                        "matchType=prefix will return results for all results under the path archive.org/about/\n"
                        "matchType=host will return results from host archive.org\n"
                        "matchType=domain will return results from host archive.org and all subhosts *.archive.org\n"
                        "The matchType may also be set implicitly by using wildcard ‘*’ at end or beginning of the url:\n"
                        "If url is ends in ‘/*’, eg url=archive.org/* the query is equivalent to url=archive.org/&matchType=prefix\n"
                        "if url starts with ‘*.’, eg url=*.archive.org/ the query is equivalent to url=archive.org/&matchType=domain")
parser.add_argument("--output", default="json", choices=['json'],
                   help="Output format (JSON)")
parser.add_argument("--gzip", default="true",
                    help="By default, CDX server returns gzip encoded data for all queries")
parser.add_argument("-fl", "--fieldorder", choices=['timestamp', 'mimetype'],
                    help="Customize the fields returned from the cdx server")
parser.add_argument("--filter_from",
                    help="from yyyyMMddhhmmss")
parser.add_argument("--filter_to",
                    help="to yyyyMMddhhmmss")
parser.add_argument("--limit", default="16",
                    help="Set limit= N to return the first N results.\n"
                         "Set limit= -N to return the last N results. The query may be slow as it begins reading from the beginning of the search space and skips all but last N results.")
parser.add_argument("--fastlatest",
                    help="may be set to return some number of latest results for an exact match and is faster than the standard last results search. The number of results is at least 1 so limit=-1 implies this setting. The number of results may be greater >1 when a secondary index format (such as ZipNum) is used, but is not guaranteed to return any more than 1 result. Combining this setting with limit= will ensure that no more than N last results.")
parser.add_argument("--offset",
                    help="The offset= M param can be used in conjunction with limit to ‘skip’ the first M records. This allows for a simple way to scroll through the results.\n"
                         "However, the offset/limit model does not scale well to large querties since the CDX server must read and skip through the number of results specified by offset, so the CDX server begins reading at the beginning every time.")
parser.add_argument("--save", type=bool,
                    help="Save result as json")

# Parse arguments
args = parser.parse_args()

def_url = 'http://web.archive.org/cdx/search/cdx?url='

args_url = ''

print(args)

def create_url():
    global args_url
    if args.url:
        args_url = (def_url + args.url)
    if args.matchtype:
        args_url = (args_url + '&matchType=' + args.matchtype)
    if args.output:
        args_url = (args_url + '&output=' + args.output)
    if args.gzip:
        args_url = (args_url + '&gzip=' + args.gzip)
    if args.fieldorder:
        args_url = (args_url + '&fl=' + args.fieldorder)
    if args.filter_from:
        args_url = (args_url + '&from=' + args.filter_from)
    if args.filter_to:
        args_url = (args_url + '&to=' + args.filter_to)
    if args.limit:
        args_url = (args_url + '&limit=' + args.limit)
    if args.fastlatest:
        args_url = (args_url + '&fastLatest=' + args.fastlatest)
    if args.offset:
        args_url = (args_url + '&offset=' + args.offset)
    print(f'URL result: {args_url}')

create_url()

json_string = None

def output_json():
    response = requests.get(args_url)
    result = response.json()
    global json_string
    json_string = json.dumps(result, indent=4)
    if json_string == '[]':
        print('Empty output!')
        pass
    else:
        print(json_string)
        return json_string
        create_json()

def create_json():
    current_dateTime = datetime.now()
    if args.save == 'true':
        with open(f'{current_dateTime.year}-{current_dateTime.month}-{current_dateTime.day}-{current_dateTime.hour}-{current_dateTime.minute}-{current_dateTime.second}.json', 'w') as outfile:
            outfile.write(json_string)
    else:
        pass

output_json()
