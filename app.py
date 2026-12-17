import dns.resolver
from progargs import *

_domain = args.domain
_record = args.record
answer = None

if len(_record) > 1:
    answer = {}

    for records in range(len(_record)):
        try :
            answer[_record[records]] = dns.resolver.resolve(_domain, _record[records])

        except dns.resolver.NoAnswer:
            raise Exception(f'This domain has no record {_record[records]}.')
        
        except dns.resolver.NoNameservers:
            raise Exception('This domain has no record NS!.')
        
    if answer:
        print(f'Your domain has {answer.keys()} records.')


elif len(_record) == 1 :
    try:
        answer = dns.resolver.resolve(_domain, *_record)
    
    except dns.resolver.NoAnswer:
        raise Exception("Your domain didn't answer to this record.")
    
    for data in answer:
        print(data)
    print(f'There is your information of {_domain}')