import os
import time
import random
import requests
from datetime import datetime
import pytz
from colorama import Fore, Style, init
import warnings
import sys

os.system('clear' if os.name == 'posix' else 'cls')

warnings.filterwarnings('ignore')
if not sys.warnoptions:
    os.environ["PYTHONWARNINGS"] = "ignore"

init(autoreset=True)

class BotTemplate:
    def __init__(self):
        pass
    
    def get_wib_time(self):
        wib = pytz.timezone('Asia/Jakarta')
        return datetime.now(wib).strftime('%H:%M:%S')
    
    def print_banner(self):
        banner = f"""
{Fore.CYAN}SIXR AUTO BOT{Style.RESET_ALL}
{Fore.WHITE}By: FEBRIYAN{Style.RESET_ALL}
{Fore.CYAN}============================================================{Style.RESET_ALL}
"""
        print(banner)
    
    def log(self, message, level="INFO"):
        time_str = self.get_wib_time()
        
        if level == "INFO":
            color = Fore.CYAN
            symbol = "[INFO]"
        elif level == "SUCCESS":
            color = Fore.GREEN
            symbol = "[SUCCESS]"
        elif level == "ERROR":
            color = Fore.RED
            symbol = "[ERROR]"
        elif level == "WARNING":
            color = Fore.YELLOW
            symbol = "[WARNING]"
        elif level == "CYCLE":
            color = Fore.MAGENTA
            symbol = "[CYCLE]"
        else:
            color = Fore.WHITE
            symbol = "[LOG]"
        
        print(f"[{time_str}] {color}{symbol} {message}{Style.RESET_ALL}")
    
    def random_delay(self):
        delay = random.randint(2, 5)
        self.log(f"Delay {delay} seconds...", "INFO")
        time.sleep(delay)
    
    def show_menu(self):
        print(f"{Fore.CYAN}============================================================{Style.RESET_ALL}")
        print(f"{Fore.CYAN}Select Mode:{Style.RESET_ALL}")
        print(f"{Fore.GREEN}1. Run with proxy")
        print(f"2. Run without proxy{Style.RESET_ALL}")
        print(f"{Fore.CYAN}============================================================{Style.RESET_ALL}")
        
        while True:
            try:
                choice = input(f"{Fore.GREEN}Enter your choice (1/2): {Style.RESET_ALL}").strip()
                if choice in ['1', '2']:
                    return choice
                else:
                    print(f"{Fore.RED}Invalid choice! Please enter 1 or 2.{Style.RESET_ALL}")
            except KeyboardInterrupt:
                print(f"\n{Fore.RED}Program terminated by user.{Style.RESET_ALL}")
                exit(0)
    
    def countdown(self, seconds):
        for i in range(seconds, 0, -1):
            hours = i // 3600
            minutes = (i % 3600) // 60
            secs = i % 60
            print(f"\r[COUNTDOWN] Next cycle in: {hours:02d}:{minutes:02d}:{secs:02d} ", end="", flush=True)
            time.sleep(1)
        print("\r" + " " * 60 + "\r", end="", flush=True)

    def read_file(self, filename):
        if not os.path.exists(filename):
            return []
        with open(filename, 'r') as file:
            return [line.strip() for line in file if line.strip()]

    def format_proxy(self, proxy_str):
        if not proxy_str.startswith('http'):
            proxy_str = f"http://{proxy_str}"
        return {
            "http": proxy_str,
            "https": proxy_str
        }

    def run(self):
        self.print_banner()
        choice = self.show_menu()
        
        tokens = self.read_file('accounts.txt')
        proxies = self.read_file('proxy.txt')
        
        if not tokens:
            self.log("accounts.txt not found or empty", "ERROR")
            return
            
        if choice == '1':
            self.log("Running with proxy", "INFO")
        else:
            self.log("Running without proxy", "INFO")
        
        self.log(f"Loaded {len(tokens)} accounts successfully", "INFO")
        print(f"\n{Fore.CYAN}============================================================{Style.RESET_ALL}\n")
        
        cycle = 1
        while True:
            self.log(f"Cycle {cycle} Started", "CYCLE")
            print(f"{Fore.CYAN}------------------------------------------------------------{Style.RESET_ALL}")
            
            success_count = 0
            total_accounts = len(tokens)
            
            for i, token in enumerate(tokens):
                self.log(f"Account {i+1}/{total_accounts}", "INFO")
                
                proxy_dict = None
                if choice == '1' and proxies:
                    current_proxy = proxies[i % len(proxies)]
                    proxy_dict = self.format_proxy(current_proxy)
                    self.log(f"Proxy: {current_proxy}", "INFO")
                else:
                    self.log(f"Proxy: No Proxy", "INFO")
                
                headers = {
                    "accept": "application/json, text/plain, */*",
                    "accept-language": "en-US,en;q=0.9",
                    "authorization": f"Bearer {token}",
                    "origin": "https://powerplay.sixrcricket.com",
                    "referer": "https://powerplay.sixrcricket.com/",
                    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36",
                    "x-timezone": "Asia/Jakarta"
                }
                
                try:
                    res_acc = requests.get("https://api-othvhg.sixrcricket.com/api/users/accounts", headers=headers, proxies=proxy_dict, timeout=15)
                    if res_acc.status_code == 200:
                        email = res_acc.json().get('accounts', {}).get('google', {}).get('username', 'Unknown Email')
                        self.log(f"{email}", "INFO")
                        time_str = self.get_wib_time()
                        print(f"[{time_str}] {Fore.GREEN}[SUCCESS] Login successful!{Style.RESET_ALL}")
                    else:
                        self.log(f"Login failed: HTTP {res_acc.status_code}", "ERROR")
                        if i < total_accounts - 1:
                            print(f"{Fore.WHITE}............................................................{Style.RESET_ALL}")
                        continue
                except Exception as e:
                    self.log(f"Login error: {str(e)}", "ERROR")
                    if i < total_accounts - 1:
                        print(f"{Fore.WHITE}............................................................{Style.RESET_ALL}")
                    continue
                
                self.random_delay()
                
                self.log("Processing Task: Daily Check-in", "INFO")
                try:
                    h_post = headers.copy()
                    h_post["content-length"] = "0"
                    res_ci = requests.post("https://api-othvhg.sixrcricket.com/api/checkin/perform", headers=h_post, data="", proxies=proxy_dict, timeout=15)
                    if res_ci.status_code == 200 and res_ci.json().get('success'):
                        pts = res_ci.json().get('checkIn', {}).get('pointsEarned', 0)
                        time_str = self.get_wib_time()
                        print(f"[{time_str}] {Fore.GREEN}[SUCCESS] Check-in Success! Reward: +{pts} Points{Style.RESET_ALL}")
                    else:
                        err_msg = res_ci.json().get('message', 'Already claimed') if 'application/json' in res_ci.headers.get('Content-Type', '') else 'Already claimed'
                        self.log(f"Check-in failed: {err_msg}", "WARNING")
                except Exception as e:
                    self.log(f"Check-in error: {str(e)}", "ERROR")
                    
                self.random_delay()
                
                self.log("Processing Task: Daily Spin", "INFO")
                try:
                    res_sp = requests.post("https://api-othvhg.sixrcricket.com/api/spin", headers=h_post, data="", proxies=proxy_dict, timeout=15)
                    if res_sp.status_code in [200, 201] and res_sp.json().get('success'):
                        s_pts = res_sp.json().get('result', {}).get('points', 0)
                        time_str = self.get_wib_time()
                        print(f"[{time_str}] {Fore.GREEN}[SUCCESS] Spin Success! Reward: +{s_pts} Points{Style.RESET_ALL}")
                    else:
                        err_msg = res_sp.json().get('message', 'Already claimed') if 'application/json' in res_sp.headers.get('Content-Type', '') else 'Already claimed'
                        self.log(f"Spin failed: {err_msg}", "WARNING")
                except Exception as e:
                    self.log(f"Spin error: {str(e)}", "ERROR")
                    
                self.random_delay()
                
                self.log("Processing Task: Smart Betting", "INFO")
                try:
                    pred_set = set()
                    res_pr = requests.get("https://api-othvhg.sixrcricket.com/api/predictions?page=1&limit=0", headers=headers, proxies=proxy_dict, timeout=15)
                    if res_pr.status_code == 200:
                        for p in res_pr.json().get('predictions', []):
                            mv = p.get('match')
                            pred_set.add(mv.get('_id') if isinstance(mv, dict) else mv)
                            
                    res_m = requests.get("https://api-othvhg.sixrcricket.com/api/matches?page=1&limit=0", headers=headers, proxies=proxy_dict, timeout=15)
                    if res_m.status_code == 200:
                        av_m = [m for m in res_m.json().get('matches', []) if m.get('status') == 'betting_started' and not m.get('bettingLocked')]
                        b_count = 0
                        for m in av_m:
                            mid = m.get('_id')
                            ta, tb = m.get('teamA', {}).get('name', 'A'), m.get('teamB', {}).get('name', 'B')
                            mbet = m.get('minBet', 10)
                            
                            if mid in pred_set:
                                continue
                                
                            oa, ob = m.get('odds', {}).get('teamA'), m.get('odds', {}).get('teamB')
                            if oa is not None and ob is not None:
                                p_team = "team_a" if float(oa) < float(ob) else "team_b"
                                p_name = ta if p_team == "team_a" else tb
                            else:
                                p_team = random.choice(["team_a", "team_b"])
                                p_name = ta if p_team == "team_a" else tb
                                
                            res_b = requests.post("https://api-othvhg.sixrcricket.com/api/predictions", headers=headers, json={"matchId": mid, "prediction": p_team, "amount": mbet}, proxies=proxy_dict, timeout=15)
                            if res_b.status_code in [200, 201] and res_b.json().get('success'):
                                self.log(f"Bet {mbet} pts on {p_name} ({ta} vs {tb})", "SUCCESS")
                                b_count += 1
                                time.sleep(1.5)
                                
                        if b_count == 0:
                            self.log("No new matches available to bet", "WARNING")
                except Exception as e:
                    self.log(f"Betting error: {str(e)}", "ERROR")
                
                self.random_delay()
                
                try:
                    res_me = requests.get("https://api-othvhg.sixrcricket.com/api/auth/me", headers=headers, proxies=proxy_dict, timeout=15)
                    if res_me.status_code == 200:
                        ud = res_me.json().get('user', {})
                        tp = ud.get('points', 0)
                        tl = ud.get('level', 0)
                        tr = ud.get('rank', 'N/A')
                        time_str = self.get_wib_time()
                        print(f"[{time_str}] {Fore.GREEN}[SUCCESS] Total Points: {tp} | Level: {tl} | Rank: {tr}{Style.RESET_ALL}")
                except Exception:
                    pass
                
                success_count += 1
                
                if i < total_accounts - 1:
                    print(f"{Fore.WHITE}............................................................{Style.RESET_ALL}")
                    time.sleep(2)
            
            print(f"{Fore.CYAN}------------------------------------------------------------{Style.RESET_ALL}")
            self.log(f"Cycle {cycle} Complete | Success: {success_count}/{total_accounts}", "CYCLE")
            print(f"{Fore.CYAN}============================================================{Style.RESET_ALL}\n")
            
            cycle += 1
            
            self.countdown(86400)

if __name__ == "__main__":
    bot = BotTemplate()
    bot.run()
