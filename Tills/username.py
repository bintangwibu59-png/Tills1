#!/usr/bin/env python3
# Email OSINT Module - Verification & Breach Check

import requests
import re
import dns.resolver
from colorama import Fore, Style

class EmailOSINT:
    def __init__(self):
        self.hibp_api = "https://haveibeenpwned.com/api/v3/breachedaccount/"
        
    def validate_format(self, email):
        """Validate email format"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
        
    def get_domain(self, email):
        """Extract domain from email"""
        return email.split('@')[1]
        
    def check_mx_records(self, domain):
        """Check MX records for domain"""
        try:
            mx_records = dns.resolver.resolve(domain, 'MX')
            return [str(mx.exchange) for mx in mx_records]
        except:
            return []
            
    def check_breach(self, email):
        """Check if email appears in data breaches"""
        try:
            headers = {'hibp-api-key': ''}  # Optional: add API key for higher rate limit
            response = requests.get(
                self.hibp_api + email,
                headers={'User-Agent': 'Nsociety-OSINT'},
                timeout=15
            )
            
            if response.status_code == 200:
                breaches = response.json()
                return breaches
            elif response.status_code == 404:
                return []
            else:
                return []
        except:
            return []
            
    def lookup(self, email):
        """Main email lookup function"""
        results = {
            "email": email,
            "valid_format": self.validate_format(email),
            "domain": self.get_domain(email),
            "mx_records": [],
            "breaches": [],
            "disposable": False
        }
        
        print(f"{Fore.CYAN}[*] Validating email format...{Style.RESET_ALL}")
        
        if not results['valid_format']:
            formatted = f"""
{Fore.RED}═══════════════════════════════════════════════════════════════
{Fore.RED}EMAIL OSINT RESULTS - {email}
{Fore.RED}═══════════════════════════════════════════════════════════════
{Fore.RED}[✗] Invalid email format!
{Fore.RED}═══════════════════════════════════════════════════════════════{Style.RESET_ALL}
"""
            return {"formatted": formatted, "raw": results}
            
        print(f"{Fore.CYAN}[*] Checking MX records...{Style.RESET_ALL}")
        results['mx_records'] = self.check_mx_records(results['domain'])
        
        print(f"{Fore.CYAN}[*] Checking data breaches...{Style.RESET_ALL}")
        results['breaches'] = self.check_breach(email)
        
        # Format output
        formatted = f"""
{Fore.YELLOW}═══════════════════════════════════════════════════════════════
{Fore.GREEN}EMAIL OSINT RESULTS - {email}
{Fore.YELLOW}═══════════════════════════════════════════════════════════════
{Fore.CYAN}Email Format: {Fore.GREEN}Valid ✓
{Fore.CYAN}Domain: {Fore.WHITE}{results['domain']}
{Fore.CYAN}MX Records:{Style.RESET_ALL}
"""
        
        for mx in results['mx_records']:
            formatted += f"\n{Fore.WHITE}  • {mx}"
            
        if not results['mx_records']:
            formatted += f"\n{Fore.RED}  No MX records found"
            
        formatted += f"\n\n{Fore.YELLOW}───────────────────────────────────────────────────────────────"
        formatted += f"\n{Fore.RED}⚠️  BREACH CHECK ⚠️{Style.RESET_ALL}\n"
        
        if results['breaches']:
            formatted += f"{Fore.RED}[!] Email found in {len(results['breaches'])} breaches!{Style.RESET_ALL}\n"
            for breach in results['breaches'][:10]:
                formatted += f"\n{Fore.WHITE}  • {breach.get('Name', 'Unknown')} ({breach.get('BreachDate', 'Unknown date')})"
        else:
            formatted += f"{Fore.GREEN}[✓] No breaches found for this email{Style.RESET_ALL}"
            
        formatted += f"\n\n{Fore.YELLOW}───────────────────────────────────────────────────────────────{Style.RESET_ALL}"
        
        return {
            "formatted": formatted,
            "raw": results
        }