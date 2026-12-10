# Meme Generator

Preprosta spletna aplikacija za ustvarjanje memov.

## Uporabljene tehnologije

- Python 3.12
- Flask – spletno ogrodje
- Pillow – obdelava slik
- HTML in CSS – uporabniški vmesnik
- Docker – zagon aplikacije v kontejnerju

## Funkcionalnosti

Aplikacija omogoča nalaganje slike, vnos zgornjega in spodnjega napisa ter generiranje in prikaz mema v brskalniku.

## Zagon z Dockerjem

Gradnja Docker slike:

`docker build -t meme-generator .`

Zagon kontejnerja:

`docker run --name meme-generator -p 5000:5000 meme-generator`

Aplikacija je običajno dostopna na naslovu http://localhost:5000.

Delujoče kontejnerje preverimo z ukazom:

`docker ps`
