import dns.resolver

def check_resolution(domain):
    """Does the domain resolve to an IP address?"""
    try:
        answers = dns.resolver.resolve(domain, "A")
        ips = [str(r) for r in answers]
        return {
            "domain": domain,
            "resolves": True,
            "ips": ips
        }
    except dns.resolver.NXDOMAIN:
        return {
            "domain": domain,
            "resolves": False,
            "reason": "Domain does not exist"
        }
    except dns.resolver.NoAnswer:
        return {
            "domain": domain,
            "resolves": False,
            "reason": "No A record found"
        }
    except Exception as e:
        return {
            "domain": domain,
            "resolves": False,
            "reason": str(e)
        }


def check_dnssec(domain):
    """Is the domain DNSSEC signed?"""
    try:
        dns.resolver.resolve(domain, "DNSKEY")
        return {
            "domain": domain,
            "dnssec": "signed"
        }
    except dns.resolver.NoAnswer:
        return {
            "domain": domain,
            "dnssec": "unsigned"
        }
    except Exception as e:
        return {
            "domain": domain,
            "dnssec": "unknown",
            "error": str(e)
        }


if __name__ == "__main__":
    domains = ["google.com", "cloudflare.com", "icann.org"]
    
    for d in domains:
        res = check_resolution(d)
        dnssec = check_dnssec(d)
        
        # combine both results
        result = {**res, **dnssec}
        print(result)