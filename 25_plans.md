## Ievade
1. Ar spēlētāju sasveicināties.
2. Palūgt spēlētājamm, lai izvēlas un ievada savu mīļāko skaitli no 1 līdz 100

## Apstrāde
3. Spēle izvēlas skaitli no 1 līdz 5 pēc nejaušības ar kuru reizināt spēlētāja izvēlēto skaitli.
4. Pēc iegūtā rezultāta spēle uztver tiko sareizināto skaitli kā spēlētāja ievadīto skaitli.

## Izvade
5. Ja spēlētāja ievadītais skaitlis ir augstāks nekā 167, spēle ekrānā izvada frāzi TU ESI UZVARĒTĀJS.
6. Ja spēlētāja ievadītais skaitlis ir zemāks nekā 167, spēle ekrānā izvada frāzi MĒĢINA VELREIZ .


## Tabula

| Mainīgā vārds | Datu tips | Ko glabā |
| `speletaja_vards` | `int` | Spēlētāja skaitlis |
| `nejausais_skaitlis` | `int` | Nejaušais skaitlis |
| `rezultats` | `int` | Jaunais spēlētāja skitlis |

## Formula 

Formula: `rezultats = speletaja_skaitlis * nejausais_skaitlis`

- No `input()` nāk: `speletaja_skaitlis`
- Tiek izrēķināts: `rezultats`


# Mazais komplekts
speletaja_skaitlis = 7, nejausais_skaitlis = 2  rezultats = 7 * 2 = 14

# Vidējais komplekts
speletaja_skaitlis = 24, nejausais_skaitlis = 4  rezultats = 24 * 4 = 96

# Lielais komplekts
speletaja_skaitlis = 92, nejausais_skaitlis = 5  rezultats = 92 * 5 = 460


## Secinājums
Formulu vērts pārbaudīt pirms visas programmas rakstīšanas, lai ātrāk varētu pamanīt kļūdas aprēķinā, kad vēl nav pievienoti pārējie mainīgie un nosacījumi.