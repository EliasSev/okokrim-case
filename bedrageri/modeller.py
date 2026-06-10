"""
Datamodeller for bedragerianmeldelser.

Modulen inneholder dataklasser som representerer strukturen på en anmeldelse.
"""
from dataclasses import dataclass
from datetime import date, datetime


@dataclass
class Anmeldelse:
    """Representerer én politianmeldelse om bedrageri."""
    anmeldelse_id:        str
    fodselsnr_fornaermet: str
    fodselsnr_mistenkt:   str | None
    kontonr_fornaermet:   str | None
    kontonr_mistenkt:     str | None
    beskrivelse:          str | None
    hendelse_dato:        date
    kilde_fil:            str
    innlastet_tidspunkt:  datetime
    batch_id:             str
