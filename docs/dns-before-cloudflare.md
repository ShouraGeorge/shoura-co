# shoura.co — DNS as it stood before moving to Cloudflare

Read live from the authoritative nameservers on 2026-11-28, not copied from a
control panel, so this is what the internet actually answered.

Nameservers at the time: dns1.registrar-servers.com / dns2.registrar-servers.com
(Namecheap BasicDNS)

## Must be recreated in Cloudflare exactly — email depends on these

| Type | Name | Value | Priority |
|---|---|---|---|
| MX | @ | mx.zoho.com | 10 |
| MX | @ | mx2.zoho.com | 20 |
| MX | @ | mx3.zoho.com | 50 |
| TXT | @ | `v=spf1 include:zohomail.com ~all` | — |
| TXT | zmail._domainkey | `v=DKIM1; k=rsa; p=MIGfMA0GCSqGSIb3DQEBAQUAA4GNADCBiQKBgQCF+Y/ncCcxc2s7sYjpAvJUzwbhO7WB5FYbc/zv504b3aLchOK/IumnErdb2hLw4n4+IroiXbc+vZX2kdTinn0B2Lbe7fVpHeZbCYzpMD8LnoHilDqQ/slJ2r/YX3nMqBqE8KtQqT1RkSmh8xlEVelLxLMLoqFWzZcM1A5h0mTVJQIDAQAB` | — |
| TXT | _dmarc | `v=DMARC1; p=none; rua=mailto:info@shoura.co; fo=1` | — |

## Also recreate

| Type | Name | Value |
|---|---|---|
| TXT | @ | `google-site-verification=CxwgMYvx9ko6XnX8_vUscs3jN8cxyS-PRdTm9PG4iHE` |
| CNAME | www | shoura-co.pages.dev |

## Deliberately NOT recreated

| Type | Name | Value | Why |
|---|---|---|---|
| A | @ | 162.255.119.86 | Namecheap's URL-redirect service. HTTP only, no certificate, so Chrome showed a security warning on shoura.co. This is the record being replaced: the apex becomes a Pages custom domain. |

## Checked and absent

No AAAA on the apex, no CAA, and none of the common subdomains exist
(mail, autodiscover, autoconfig, ftp, cpanel, webmail, blog, admin, api,
smtp, imap, pop, _domainconnect, zb, calendar, docs, store, shop, app,
cdn, m, dev, staging, test).

## Rollback

Set the nameservers at Namecheap back to dns1.registrar-servers.com and
dns2.registrar-servers.com. The Namecheap records above are not deleted by
moving nameservers, so the old setup returns on its own, usually within the hour.

---

## Migration completed — 2026-11-28, 20:40 Cairo

Nameservers at Namecheap: `buck.ns.cloudflare.com`, `ullis.ns.cloudflare.com`
(Custom DNS; the domain itself stays registered at Namecheap, unchanged.)

Verified from Cloudflare's resolver after the switch:
- MX: 10 mx.zoho.com, 20 mx2.zoho.com, 50 mx3.zoho.com — intact
- SPF, DKIM (zmail._domainkey), DMARC, Google verification — all intact
- Apex and www resolve to Cloudflare edge IPs
- Universal SSL certificate Active for `shoura.co` and `*.shoura.co`, to 2027-02-26
- https://shoura.co/marketplace.html → 301 → https://www.shoura.co/marketplace

Apex handling: A record `@` → 192.0.2.1 (reserved documentation address, proxied;
it never receives traffic) plus a Redirect Rule named "Apex to www":

    when:   http.host eq "shoura.co"
    then:   concat("https://www.shoura.co", http.request.uri.path)
    status: 301, preserve query string

The placeholder exists only so the hostname is proxied; the rule answers at
Cloudflare's edge before any origin is contacted.

Also set during the move: Bot Preference Sync off, so robots.txt stays exactly
as the build produces it. AI crawler policies left at Allow.
SSL/TLS encryption mode: Full.
