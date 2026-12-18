# CI kontrollimine

| Katse | Oodatav tulemus | Tegelik tulemus | Selgitus |
|-------|-----------------|-----------------|----------|
| Korrektne programm | Läbib kõik kontrollid (roheline). | Läbis kõik kontrollid. | Koodis ei olnud süntaksi- ega käitusaegseid vigu, programm töötas nii nagu peab. |
| Süntaksiviga | Ebaõnnestub kohe süntaksikontrolli sammus. | Ebaõnnestus süntaksikontrollis. | Koolon oli puudu (`SyntaxError`), seega kood ei vastanud Pythoni reeglitele ja rakenduse käivitamiseni (`Run application`) ei jõutudki. |
| Käitusaegne viga | Süntaksikontroll läheb läbi, aga käivitamisel tekib viga. | Süntaksikontroll läbis, `Run application` ebaõnnestus. | Kood oli reeglite järgi õigesti kirjutatud, aga käivitamisel tekkis nulliga jagamise viga (`ZeroDivisionError`), mille peale programm jooksis kokku. |
| Loogikaviga | Programm läheb läbi, aga tulemus on tegelikult vale. | Läbis kõik kontrollid (roheline). | CI ei saanud aru, et pindala arvutamiseks oli liitmine (`+`) korrutamise (`*`) asemel. Kood jooksis vigadeta ja printis lihtsalt vale vastuse (9 mitte 20). |

## Järeldused

1. **Milliseid vigu suudab meie CI tuvastada?**  
   Meie praegune CI saab aru süntaksivigadest (näiteks kui koolon on puudu või midagi valesti kirjutatud) ja käitusaegsetest vigadest, mis programmi käivitamisel kokku jooksutavad (näiteks nulliga jagamine).

2. **Milliseid vigu meie CI veel ei tuvasta?**  
   CI ei tuvasta loogikavigu. Kui kood on tehniliselt õigesti kirjutatud ja ei jookse kokku, arvab CI, et kõik on korras – isegi siis, kui valem on vale ja programm annab mõttetu vastuse.

3. **Miks on vaja üksusteste?** 
   Üksusteste on vaja selleks, et kontrollida, kas programm arvutab ja käitub ka sisuliselt õigesti. Kui meil oleks test, mis kontrollib, et 4 ja 5 korrutamisel saadakse 20, oleks CI kohe ära tabanud, et pindala valemis on viga.