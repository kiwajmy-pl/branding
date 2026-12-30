# GitHub organizacji

| Plik | Gdzie wgrać | Rozmiar |
|---|---|---|
| `awatar-500.png` | organizacja → Settings → „Upload new picture” | 500 × 500 |
| `baner-readme-1280x400.png` | na górze README profilu organizacji (tekst niżej) | 1280 × 400 |
| `podglad-strona-1280x640.png` | repo `kiwajmy.pl` → Settings → „Social preview” | 1280 × 640 |
| `podglad-branding-1280x640.png` | repo `branding` → Settings → „Social preview” | 1280 × 640 |

- **Awatar i podgląd linku wgrywa się ręcznie** w ustawieniach na stronie GitHuba.
- **Podgląd linku działa tylko dla repozytorium publicznego.** Repozytorium `kiwajmy.pl`
  jest prywatne, więc jego plik czeka. Limit pliku: 1 MB ([GitHub](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview)).
- **README profilu organizacji** to plik `profile/README.md` w publicznym repozytorium [`.github`](https://github.com/kiwajmy-pl/.github).
  Po zmianie banera trzeba skopiować go także tam.

## Tekst README profilu

```markdown
![Kiwajmy! Technika piłki nożnej dla dzieci 7+](baner-readme-1280x400.png)

Krótkie filmy, z których dzieci od 7 lat uczą się techniki piłki nożnej, same albo z rodzicem.
```
