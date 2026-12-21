# Fleet & Forks

- `saker.json`: alle saker, `hovedsak`, `oppdatert` og `tall` (de tre store tallene).
- `mal.html`: design og faste tekster. Dataene settes inn der det står `/*DATA*/null`.
- `build.py`: kontrollerer sakene og bygger `docs/index.html`. Kjør `python3 build.py`.

Felt per sak: `id`, `tema`, `dato` (ÅÅÅÅ-MM-DD, tom = fast veiledning), `kilde`, `url`, `sprak` (kildespråk, f.eks. `ja` eller `en, zh`), valgfritt `ekstra` ([{kilde, url}]), og `no`/`en` med `tittel`, `tekst`, `poeng`, `laer` («Hva kan vi lære?»).

Temaer: truck, service, robot, flate, kurs, lager, ma, sikkerhet. Nye temaer må inn i `build.py` (TEMA) og `mal.html` (K og T).

Siden viser 10 saker og laster 10 til når man scroller, til alt er vist. `noindex` står i malen og skal ikke fjernes før Allan sier ja.

Daglig utgave: en planlagt kjøring hver morgen følger `REDAKSJON.md`, legger inn opptil 10 nye saker og pusher til `main`.
