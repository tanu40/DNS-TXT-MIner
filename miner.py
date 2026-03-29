import dns.resolver
import sys

def get_txt_records(domain):
    try:
        answers = dns.resolver.resolve(domain, 'TXT')
        
        print(f"\n[+] TXT Records for {domain}:\n")
        
        for rdata in answers:
            txt_record = ''.join([part.decode() for part in rdata.strings])
            print(f"- {txt_record}")

            with open("output.txt", "a") as f:
                f.write(f"{domain}: {txt_record}\n")

    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    # Clear old output file before running
    open("output.txt", "w").close()

    if len(sys.argv) > 1:
        get_txt_records(sys.argv[1])
    else:
        domain = input("Enter domain: ")
        get_txt_records(domain)