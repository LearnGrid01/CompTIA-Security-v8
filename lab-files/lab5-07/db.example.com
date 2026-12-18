$ORIGIN example.com.
$TTL 300
@       IN  SOA  ns1.example.com. hostmaster.example.com. (
                 2026121601 ; serial
                 3600       ; refresh
                 600        ; retry
                 604800     ; expire
                 300 )      ; minimum TTL
@       IN  NS   ns1.example.com.
ns1     IN  A    127.0.0.1
@       IN  MX   10 mail.example.com.
mail    IN  A    203.0.113.25

; Email authentication records
@               IN  TXT  "v=spf1 mx ip4:203.0.113.25 ~all"
_dmarc          IN  TXT  "v=DMARC1; p=none; rua=mailto:dmarc-reports@example.com"
default._bimi   IN  TXT  "v=BIMI1; l=https://brand.example.com/logo.svg; a="
