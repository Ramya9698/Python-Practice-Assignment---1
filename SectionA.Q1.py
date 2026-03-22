# Q1. DNS & Domain Name Resolution

# (a) Domain name explanation:
# A domain name is:
Ans:- Unique, Human readable & Easier for humans to remember the IP addresses
Example:- google.com

# (b) DNS resolution steps:
# Step 1: User Types: google.com
# Step 2: Browser does not understand domain names directly. It needs: Public IP address
# Step 3: Browser asks a DNS Resolver: "What is the IP address of google.com?"
# Step 4: DNS resolver returns the IP address. Example mapping: google.com → 18.xx.xx.xx

# (c) 8.8.8.8 is: Google DNS &  1.1.1.1 is: Cloudflare DNS

# (d) Command to check DNS: ipconfig 
# Fix: Solution

Steps:
1. Go to network settings
2. Change DNS from
Automatic
to
Manual
3. Enter Google DNS
8.8.8.8
After that:
Internet started working again

# (e) HTTP vs HTTPS:
HTTP - Not secured
HTTPS - Secured
These are communication protocols between client and server.