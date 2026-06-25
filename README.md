# SKY Wordlist Generator

Generator wordlist CLI sederhana untuk membuat daftar kata yang lebih luas dan berguna untuk berbagai kebutuhan, seperti:

- password
- user
- email
- path
- subdomain
- common
- full
- custom

## Fitur

- Mode built-in: passwd, user, email, path, subdomain, common, full, custom
- Mode realistis: password_realistic, username_realistic, email_full, company, mixed_full
- Menghasilkan variasi kata, angka, simbol, dan kombinasi kata
- Menyimpan hasil ke file teks

## Cara Pakai

```bash
python wordlist_generator.py passwd -c 200 -o pass.txt
python wordlist_generator.py user -c 200 -o users.txt
python wordlist_generator.py email -c 200 -o emails.txt
python wordlist_generator.py full -c 200 -o full.txt
python wordlist_generator.py custom -w alpha beta -c 200 -o custom.txt
```

## Pengujian

```bash
python -m unittest discover -s tests -v
```
