#!/usr/bin/env python3
# Nsociety OSINT Tool - Full Working Version
# Inspired by Mr.Holmes but with ALL WORKING APIs

import os
import sys
import json
import time
from datetime import datetime
from colorama import init, Fore, Style

init(autoreset=True)

# Import modules
from modules.username import UsernameOSINT
from modules.email import EmailOSINT
from modules.phone import PhoneOSINT
from modules.domain import DomainOSINT
from modules.ip import IPOSINT
from modules.dork import DorkGenerator
from modules.metadata import MetadataExtractor
from modules.reports import ReportGenerator

class Nsociety:
    def __init__(self):
        self.username_osint = UsernameOSINT()
        self.email_osint = EmailOSINT()
        self.phone_osint = PhoneOSINT()
        self.domain_osint = DomainOSINT()
        self.ip_osint = IPOSINT()
        self.dork_gen = DorkGenerator()
        self.metadata_extractor = MetadataExtractor()
        self.report_gen = ReportGenerator()
        self.results = {}
        
    def banner(self):
        banner = f"""
{Fore.CYAN}╔══════════════════════════════════════════════════════════════╗
{Fore.CYAN}║                    ✦ NSOCIETY OSINT ✦                        ║
{Fore.CYAN}╠══════════════════════════════════════════════════════════════╣
{Fore.CYAN}║  {Fore.WHITE}Advanced Open Source Intelligence Toolkit                     {Fore.CYAN}║
{Fore.CYAN}║  {Fore.WHITE}Author: Nsociety | For Ethical Use Only                      {Fore.CYAN}║
{Fore.CYAN}╚══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}
"""
        print(banner)
        
    def menu(self):
        menu = f"""
{Fore.YELLOW}═══════════════════════════════════════════════════════════════
{Fore.CYAN}                         MAIN MENU
{Fore.YELLOW}═══════════════════════════════════════════════════════════════

{Fore.GREEN}[1]  {Fore.WHITE}Username OSINT     {Fore.BLACK}»{Fore.WHITE} Search across 50+ platforms
{Fore.GREEN}[2]  {Fore.WHITE}Email OSINT        {Fore.BLACK}»{Fore.WHITE} Email verification & breach check
{Fore.GREEN}[3]  {Fore.WHITE}Phone OSINT        {Fore.BLACK}»{Fore.WHITE} Phone number lookup & carrier info
{Fore.GREEN}[4]  {Fore.WHITE}Domain OSINT       {Fore.BLACK}»{Fore.WHITE} WHOIS, DNS, subdomain enumeration
{Fore.GREEN}[5]  {Fore.WHITE}IP OSINT           {Fore.BLACK}»{Fore.WHITE} IP geolocation & abuse check
{Fore.GREEN}[6]  {Fore.WHITE}Google Dorking     {Fore.BLACK}»{Fore.WHITE} Generate advanced search queries
{Fore.GREEN}[7]  {Fore.WHITE}Metadata Extractor {Fore.BLACK}»{Fore.WHITE} Extract EXIF from images
{Fore.GREEN}[8]  {Fore.WHITE}Full Scan          {Fore.BLACK}»{Fore.WHITE} Run all modules on target
{Fore.GREEN}[9]  {Fore.WHITE}View Reports       {Fore.BLACK}»{Fore.WHITE} View saved investigation reports
{Fore.GREEN}[0]  {Fore.WHITE}Exit               {Fore.BLACK}»{Fore.WHITE} Keluar dari tools

{Fore.YELLOW}═══════════════════════════════════════════════════════════════
{Fore.CYAN}Pilih menu {Fore.WHITE}[0-9]{Fore.CYAN}: {Style.RESET_ALL}"""
        return input(menu)
        
    def clear_screen(self):
        os.system('clear' if os.name == 'posix' else 'cls')
        
    def save_report(self, target, module, data):
        """Save investigation results to report"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"reports/{module}_{target}_{timestamp}.json"
        
        os.makedirs("reports", exist_ok=True)
        
        report_data = {
            "timestamp": timestamp,
            "target": target,
            "module": module,
            "data": data
        }
        
        with open(filename, 'w') as f:
            json.dump(report_data, f, indent=4)
            
        print(f"\n{Fore.GREEN}[✓] Report saved: {filename}")
        return filename
        
    def run_username_scan(self):
        self.clear_screen()
        target = input(f"\n{Fore.CYAN}[>] Masukkan username target: {Fore.WHITE}")
        print(f"\n{Fore.YELLOW}[*] Scanning username '{target}' across platforms...{Style.RESET_ALL}\n")
        
        result = self.username_osint.search(target)
        self.results['username'] = result
        
        print(result['formatted'])
        self.save_report(target, "username", result['raw'])
        
        input(f"\n{Fore.CYAN}[✓] Tekan Enter untuk kembali ke menu...")
        
    def run_email_scan(self):
        self.clear_screen()
        target = input(f"\n{Fore.CYAN}[>] Masukkan email target: {Fore.WHITE}")
        print(f"\n{Fore.YELLOW}[*] Scanning email '{target}'...{Style.RESET_ALL}\n")
        
        result = self.email_osint.lookup(target)
        self.results['email'] = result
        
        print(result['formatted'])
        self.save_report(target, "email", result['raw'])
        
        input(f"\n{Fore.CYAN}[✓] Tekan Enter untuk kembali ke menu...")
        
    def run_phone_scan(self):
        self.clear_screen()
        target = input(f"\n{Fore.CYAN}[>] Masukkan nomor telepon (contoh: +628123456789): {Fore.WHITE}")
        print(f"\n{Fore.YELLOW}[*] Scanning phone number '{target}'...{Style.RESET_ALL}\n")
        
        result = self.phone_osint.lookup(target)
        self.results['phone'] = result
        
        print(result['formatted'])
        self.save_report(target, "phone", result['raw'])
        
        input(f"\n{Fore.CYAN}[✓] Tekan Enter untuk kembali ke menu...")
        
    def run_domain_scan(self):
        self.clear_screen()
        target = input(f"\n{Fore.CYAN}[>] Masukkan domain (contoh: example.com): {Fore.WHITE}")
        print(f"\n{Fore.YELLOW}[*] Scanning domain '{target}'...{Style.RESET_ALL}\n")
        
        result = self.domain_osint.lookup(target)
        self.results['domain'] = result
        
        print(result['formatted'])
        self.save_report(target, "domain", result['raw'])
        
        input(f"\n{Fore.CYAN}[✓] Tekan Enter untuk kembali ke menu...")
        
    def run_ip_scan(self):
        self.clear_screen()
        target = input(f"\n{Fore.CYAN}[>] Masukkan IP address: {Fore.WHITE}")
        print(f"\n{Fore.YELLOW}[*] Scanning IP '{target}'...{Style.RESET_ALL}\n")
        
        result = self.ip_osint.lookup(target)
        self.results['ip'] = result
        
        print(result['formatted'])
        self.save_report(target, "ip", result['raw'])
        
        input(f"\n{Fore.CYAN}[✓] Tekan Enter untuk kembali ke menu...")
        
    def run_dorking(self):
        self.clear_screen()
        print(f"\n{Fore.CYAN}═══════════════════════════════════════════════════════════════")
        print(f"{Fore.CYAN}                     GOOGLE DORK GENERATOR")
        print(f"{Fore.CYAN}═══════════════════════════════════════════════════════════════\n")
        
        print(f"{Fore.YELLOW}Pilih kategori dork:{Style.RESET_ALL}")
        print(f"{Fore.GREEN}[1] {Fore.WHITE}Admin/Login pages")
        print(f"{Fore.GREEN}[2] {Fore.WHITE}Sensitive files")
        print(f"{Fore.GREEN}[3] {Fore.WHITE}Database/Config files")
        print(f"{Fore.GREEN}[4] {Fore.WHITE}SQL injection vulnerable")
        print(f"{Fore.GREEN}[5] {Fore.WHITE}Open directories")
        print(f"{Fore.GREEN}[6] {Fore.WHITE}Custom dork")
        
        choice = input(f"\n{Fore.CYAN}[>] Pilih: {Fore.WHITE}")
        
        if choice == '6':
            target = input(f"{Fore.CYAN}[>] Masukkan keyword target: {Fore.WHITE}")
            dorks = self.dork_gen.custom(target)
        else:
            dorks = self.dork_gen.generate(int(choice))
            
        print(f"\n{Fore.GREEN}─────────────────────────────────────────────────────────────")
        print(f"{Fore.GREEN}                    GENERATED DORKS")
        print(f"{Fore.GREEN}─────────────────────────────────────────────────────────────\n")
        
        for i, dork in enumerate(dorks, 1):
            print(f"{Fore.WHITE}[{i}] {Fore.YELLOW}{dork}")
            
        print(f"\n{Fore.GREEN}─────────────────────────────────────────────────────────────")
        self.save_report("dorks", f"category_{choice}", {"dorks": dorks})
        
        input(f"\n{Fore.CYAN}[✓] Tekan Enter untuk kembali ke menu...")
        
    def run_full_scan(self):
        self.clear_screen()
        print(f"\n{Fore.CYAN}═══════════════════════════════════════════════════════════════")
        print(f"{Fore.CYAN}                     FULL TARGET SCAN")
        print(f"{Fore.CYAN}═══════════════════════════════════════════════════════════════\n")
        
        print(f"{Fore.YELLOW}Pilih jenis target:{Style.RESET_ALL}")
        print(f"{Fore.GREEN}[1] {Fore.WHITE}Username")
        print(f"{Fore.GREEN}[2] {Fore.WHITE}Email")
        print(f"{Fore.GREEN}[3] {Fore.WHITE}Domain")
        
        choice = input(f"\n{Fore.CYAN}[>] Pilih: {Fore.WHITE}")
        target = input(f"{Fore.CYAN}[>] Masukkan target: {Fore.WHITE}")
        
        print(f"\n{Fore.YELLOW}[*] Memulai full investigation...{Style.RESET_ALL}\n")
        
        results = {}
        
        if choice == '1':
            results['username'] = self.username_osint.search(target)['raw']
        elif choice == '2':
            results['email'] = self.email_osint.lookup(target)['raw']
        elif choice == '3':
            domain_result = self.domain_osint.lookup(target)
            results['domain'] = domain_result['raw']
            results['ip'] = self.ip_osint.lookup(domain_result['raw'].get('ip', '8.8.8.8'))['raw']
            
        self.save_report(target, "full_scan", results)
        
        print(f"\n{Fore.GREEN}[✓] Full scan completed! Report saved.")
        input(f"\n{Fore.CYAN}[✓] Tekan Enter untuk kembali ke menu...")
        
    def view_reports(self):
        self.clear_screen()
        print(f"\n{Fore.CYAN}═══════════════════════════════════════════════════════════════")
        print(f"{Fore.CYAN}                     SAVED REPORTS")
        print(f"{Fore.CYAN}═══════════════════════════════════════════════════════════════\n")
        
        reports_dir = "reports"
        if not os.path.exists(reports_dir) or len(os.listdir(reports_dir)) == 0:
            print(f"{Fore.RED}[!] Belum ada report yang tersimpan.")
            input(f"\n{Fore.CYAN}[✓] Tekan Enter untuk kembali...")
            return
            
        reports = [f for f in os.listdir(reports_dir) if f.endswith('.json')]
        
        for i, report in enumerate(reports, 1):
            print(f"{Fore.GREEN}[{i}] {Fore.WHITE}{report}")
            
        choice = input(f"\n{Fore.CYAN}[>] Pilih report (0 untuk kembali): {Fore.WHITE}")
        
        if choice != '0' and choice.isdigit():
            idx = int(choice) - 1
            if 0 <= idx < len(reports):
                filepath = os.path.join(reports_dir, reports[idx])
                with open(filepath, 'r') as f:
                    data = json.load(f)
                    
                print(f"\n{Fore.YELLOW}─────────────────────────────────────────────────────────────")
                print(f"{Fore.CYAN}Report: {reports[idx]}")
                print(f"{Fore.YELLOW}─────────────────────────────────────────────────────────────\n")
                print(json.dumps(data, indent=2))
                
        input(f"\n{Fore.CYAN}[✓] Tekan Enter untuk kembali...")
        
    def run(self):
        while True:
            self.clear_screen()
            self.banner()
            choice = self.menu()
            
            if choice == '1':
                self.run_username_scan()
            elif choice == '2':
                self.run_email_scan()
            elif choice == '3':
                self.run_phone_scan()
            elif choice == '4':
                self.run_domain_scan()
            elif choice == '5':
                self.run_ip_scan()
            elif choice == '6':
                self.run_dorking()
            elif choice == '7':
                self.run_metadata_scan()
            elif choice == '8':
                self.run_full_scan()
            elif choice == '9':
                self.view_reports()
            elif choice == '0':
                print(f"\n{Fore.GREEN}[✓] Goodbye! Nsociety signing off...{Style.RESET_ALL}")
                sys.exit(0)
            else:
                print(f"\n{Fore.RED}[!] Pilihan tidak valid!")
                time.sleep(1)
                
    def run_metadata_scan(self):
        self.clear_screen()
        print(f"\n{Fore.CYAN}═══════════════════════════════════════════════════════════════")
        print(f"{Fore.CYAN}                     METADATA EXTRACTOR")
        print(f"{Fore.CYAN}═══════════════════════════════════════════════════════════════\n")
        
        target = input(f"{Fore.CYAN}[>] Masukkan path file gambar: {Fore.WHITE}")
        
        if not os.path.exists(target):
            print(f"{Fore.RED}[!] File tidak ditemukan!")
        else:
            result = self.metadata_extractor.extract(target)
            print(result['formatted'])
            self.save_report(target, "metadata", result['raw'])
            
        input(f"\n{Fore.CYAN}[✓] Tekan Enter untuk kembali ke menu...")

if __name__ == "__main__":
    tool = Nsociety()
    tool.run()