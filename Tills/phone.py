#!/usr/bin/env python3
# Phone OSINT Module - Carrier & Location Lookup

import phonenumbers
from phonenumbers import carrier, geocoder, timezone
import requests
from colorama import Fore, Style

class PhoneOSINT:
    def __init__(self):
        pass
        
    def lookup(self, phone_number):
        """Lookup phone number information"""
        results = {
            "number": phone_number,
            "valid": False,
            "country": None,
            "carrier": None,
            "location": None,
            "timezones": []
        }
        
        print(f"{Fore.CYAN}[*] Parsing phone number...{Style.RESET_ALL}")
        
        try:
            parsed = phonenumbers.parse(phone_number, None)
            
            if phonenumbers.is_valid_number(parsed):
                results['valid'] = True
                results['country'] = geocoder.country_name_for_number(parsed, "en")
                results['location'] = geocoder.description_for_number(parsed, "en")
                results['carrier'] = carrier.name_for_number(parsed, "en")
                results['timezones'] = timezone.time_zones_for_number(parsed)
            else:
                results['valid'] = False
                
        except Exception as e:
            results['valid'] = False
            results['error'] = str(e)
            
        # Format output
        formatted = f"""
{Fore.YELLOW}═══════════════════════════════════════════════════════════════
{Fore.GREEN}PHONE OSINT RESULTS - {phone_number}
{Fore.YELLOW}═══════════════════════════════════════════════════════════════
{Fore.CYAN}Validity: {Fore.GREEN if results['valid'] else Fore.RED}{results['valid']}
"""
        
        if results['valid']:
            formatted += f"""
{Fore.CYAN}Country: {Fore.WHITE}{results['country']}
{Fore.CYAN}Location: {Fore.WHITE}{results['location']}
{Fore.CYAN}Carrier: {Fore.WHITE}{results['carrier']}
{Fore.CYAN}Timezones: {Fore.WHITE}{', '.join(results['timezones'])}
"""
        else:
            formatted += f"\n{Fore.RED}[!] Invalid phone number format!"
            
        formatted += f"\n{Fore.YELLOW}───────────────────────────────────────────────────────────────{Style.RESET_ALL}"
        
        return {
            "formatted": formatted,
            "raw": results
        }