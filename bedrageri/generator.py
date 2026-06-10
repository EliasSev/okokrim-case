"""
Genererer testdata for bedragerianmeldelser.

Modulen inneholder AnmeldelsesGenerator som genererer tilfeldige anmeldelser.
Et begrenset antall kontoer og personer går igjen på tvers av anmeldelser for å simulere
mønstre og nettverk, slik at dataen kan brukes til testing av ETL-pipelines og grafanalyse.
"""
import uuid
import random
from datetime import datetime, date
from .modeller import Anmeldelse


class AnmeldelsesGenerator:
    """Genererer testdata for bedragerianmeldelser."""

    def __init__(
            self,
            n: int,
            antall_grupper: int = 5,
            kontoer_per_gruppe: int = 4,
            antall_broer: int = 2
        ) -> None:
        """
        Initialiserer generatoren med et begrenset antall personer og kontoer
        som går igjen på tvers av anmeldelser, for å simulere mønstre.

        Args:
            n:                   Antall anmeldelser som skal genereres.
            antall_grupper:      Antall separate nettverk.
            kontoer_per_gruppe:  Antall kontoer per nettverk.
        """
        self.n        = n
        self.batch_id = f"batch_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

        self.mistenkte   = [self._generer_fnr() for _ in range(n // 3)]
        self.fornaermede = [self._generer_fnr() for _ in range(n // 2)]

        # Del kontoer inn i separate grupper som aldri blandes
        self.kontogrupper = [
            [self._generer_kontonr() for _ in range(kontoer_per_gruppe)]
            for _ in range(antall_grupper)
        ]

        # Plant en brofigur mellom gruppe 0 og gruppe 1
        for _ in range(antall_broer):
            gruppe_a, gruppe_b = random.sample(range(antall_grupper), 2)
            bro_konto = random.choice(self.kontogrupper[gruppe_a])
            self.kontogrupper[gruppe_b].append(bro_konto)

    def _generer_fnr(self) -> str:
        """
        Genererer et tilfeldig fødselsnummer på formatet ddmmyyxxxxx.

        Returns:
            Et fødselsnummer som streng på 11 siffer.
        """
        dag       = str(random.randint(1, 28)).zfill(2)
        måned     = str(random.randint(1, 12)).zfill(2)
        år        = str(random.randint(50, 99))
        tilfeldig = "".join([str(random.randint(0, 9)) for _ in range(5)])
        return dag + måned + år + tilfeldig

    def _generer_kontonr(self) -> str:
        """
        Genererer et tilfeldig kontonummer på 11 siffer.

        Returns:
            Et kontonummer som streng på 11 siffer.
        """
        return "".join([str(random.randint(0, 9)) for _ in range(11)])

    def generer_anmeldelse(self) -> Anmeldelse:
        """
        Genererer én tilfeldig anmeldelse. Noen felter settes til None
        med 10% sannsynlighet.

        Returns:
            Ett Anmeldelse-objekt med tilfeldige verdier.
        """
        anmeldelse_id = str(uuid.uuid4())

        def kanskje(verdi, sannsynlighet=0.9):
            return verdi if random.random() < sannsynlighet else None

        fodselsnr_mistenkt = kanskje(random.choice(self.mistenkte))
        beskrivelse        = kanskje("Offer ble lurt til å overføre penger")

        # Velg én tilfeldig gruppe, og plukk kontoer kun fra den gruppen
        gruppe                       = random.choice(self.kontogrupper)
        konto_a, konto_b             = random.sample(gruppe, 2)
        kontonr_fornaermet           = kanskje(konto_a)
        kontonr_mistenkt             = kanskje(konto_b)

        return Anmeldelse(
            anmeldelse_id        = anmeldelse_id,
            fodselsnr_fornaermet = random.choice(self.fornaermede),
            fodselsnr_mistenkt   = fodselsnr_mistenkt,
            kontonr_fornaermet   = kontonr_fornaermet,
            kontonr_mistenkt     = kontonr_mistenkt,
            beskrivelse          = beskrivelse,
            hendelse_dato        = date(
                random.randint(2000, 2026),
                random.randint(1, 12),
                random.randint(1, 28)
                ),
            kilde_fil            = f"raw/anmeldelse_{anmeldelse_id}.json",
            innlastet_tidspunkt  = datetime.now(),
            batch_id             = self.batch_id
        )

    def generer_alle(self) -> list[Anmeldelse]:
        """
        Genererer n anmeldelser.

        Returns:
            En liste med n Anmeldelse-objekter.
        """
        return [self.generer_anmeldelse() for _ in range(self.n)]
