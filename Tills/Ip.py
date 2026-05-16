#!/usr/bin/env python3
# IP OSINT Module - Geolocation & Threat Intel

import requests
import socket
from colorama import Fore, Style

class IPOSINT:
    def __init__(self):
        self.ip_api = "http://ip-api.com/json/"
        self.abuse_api = "https://api.abuseipdb.com/api/v2/check"
        
    def get_geolocation(self, ip):
        """Get IP geolocation data"""
        try:
            response = requests.get(self.ip_api + ip, timeout=10)
            if response.status_code == 200:
                return response.json()
            return None
        except:
            return None
            
    def lookup(self, ip):
        """Main IP lookup function"""
        results = {
            "ip": ip,
            "geolocation": None
        }
        
        print(f"{Fore.CYAN}[*] Getting geolocation data...{Style.RESET_ALL}")
        results['geolocation'] = self.get_geolocation(ip)
        
        # Format output
        formatted = f"""
{Fore.YELLOW}═══════════════════════════════════════════════════════════════
{Fore.GREEN}IP OSINT RESULTS - {ip}
{Fore.YELLOW}═══════════════════════════════════════════════════════════════
"""
        
        if results['geolocation'] and results['geolocation'].get('status') == 'success':
            geo = results['geolocation']
            formatted += f"""
{Fore.CYAN}Country: {Fore.WHITE}{geo.get('country', 'Unknown')}
{Fore.CYAN}Region: {Fore.WHITE}{geo.get('regionName', 'Unknown')}
{Fore.CYAN}City: {Fore.WHITE}{geo.get('city', 'Unknown')}
{Fore.CYAN}ZIP Code: {Fore.WHITE}{geo.get('zip', 'Unknown')}
{Fore.CYAN}Latitude: {Fore.WHITE}{geo.get('lat', 'Unknown')}
{Fore.CYAN}Longitude: {Fore.WHITE}{geo.get('lon', 'Unknown')}
{Fore.CYAN}ISP: {Fore.WHITE}{geo.get('isp', 'Unknown')}
{Fore.CYAN}Organization: {Fore.WHITE}{geo.get('org', 'Unknown')}
{Fore.CYAN}AS Number: {Fore.WHITE}{geo.get('as', 'Unknown')}
{Fore.CYAN}Mobile: {Fore.GREEN if geo.get('mobile') else Fore.RED}{geo.get('mobile', False)}
{Fore.CYAN}Proxy/VPN: {Fore.GREEN if geo.get('proxy') else Fore.RED}{geo.get('proxy', False)}
"""
        else:
            formatted += f"\n{Fore.RED}[!] Could not retrieve geolocation data"
            
        formatted += f"\n{Fore.YELLOW}───────────────────────────────────────────────────────────────{Style.RESET_ALL}"
        
        return {
            "formatted": formatted,
            "raw": results
        }