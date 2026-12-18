# Buletin fiscal — Tax Help

Noutăți legislative din surse oficiale, explicate pe înțeles, pentru modulul „Buletin fiscal” din Tax Help.

- Fișierul citit de aplicație: [`buletin_fiscal.json`](buletin_fiscal.json), publicat la
  `https://humaalex.github.io/buletin-fiscal/buletin_fiscal.json`.
- Îl actualizează un agent: verifică zilnic sursele oficiale și, o dată pe săptămână, face o ediție rezumat.
- Aici există doar informații publice despre legislație. Tax Help doar descarcă fișierul; nu trimite nimic
  despre firme, balanțe sau salariați.

## Surse acceptate

Doar oficiale (decizie Alex Huma, 18.12.2026): Monitorul Oficial, ANAF, Ministerul Finanțelor, portalul
legislativ (legislatie.just.ro), Guvernul, Camera Deputaților, Senatul, Ministerul Muncii, CNPP, CNAS,
Inspecția Muncii, BNR. Tax Help respinge orice știre cu link către alt site.

## Formatul (versiunea 1)

```json
{
  "format": 1,
  "actualizat": "2026-12-18T08:00:00+02:00",
  "editie": "Ediția săptămânală 51/2026",
  "stiri": [
    {
      "id": "2026-12-16-mo-1234",
      "titlu": "Ce se schimbă, într-o propoziție",
      "ce_se_schimba": "Explicația pe înțeles, 2–4 fraze, formulată prudent.",
      "ce_ai_de_facut": "Ce trebuie făcut și până când (opțional).",
      "stare": "proiect | adoptat | in_vigoare",
      "de_la": "2027-01-01",
      "publicat": "2026-12-16",
      "etichete": ["TVA", "Declarații"],
      "surse": [{"nume": "Monitorul Oficial nr. …", "link": "https://…"}]
    }
  ]
}
```

- `id` unic și stabil: aceeași știre păstrează același id la actualizări (Tax Help ține minte ce e citit).
- `de_la` și `publicat`: date AAAA-LL-ZZ, sau `null` când nu se cunosc.
- Etichete folosite: TVA, Impozit pe profit, Microîntreprinderi, Salarii, Contribuții, Dividende, Declarații,
  Casă și numerar, e-Factura, SAF-T, Contabilitate, Altele.
- Nimic estimat: termenele și sumele se scriu doar dacă apar în sursă. Ce nu e sigur se spune („de confirmat”).
