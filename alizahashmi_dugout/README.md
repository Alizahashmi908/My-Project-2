# Week 2 data pack

Four new data files for Week 2. Unzip this folder and copy everything inside
`data/` into the `data/` folder of your own Dugout repository, next to
`players.csv`. Nothing here replaces a Week 1 file.

| File | First used in | What it holds |
|---|---|---|
| `data/bad_teams.csv` | Session 5 | Six teams, each breaking exactly one league rule |
| `data/bad_teams.json` | Session 6 | The same six teams, written as JSON |
| `data/good_teams.json` | Session 6 | Three legal teams, for testing the API |
| `data/matches/match_01.json` to `match_04.json` | Session 6 | Matches 1 to 4 of PSL 2026, ball by ball |

After copying, your `data/` folder should look like this:

```
data/
    players.csv
    my_team.csv
    sample_teams.csv
    bad_teams.csv
    bad_teams.json
    good_teams.json
    matches/
        match_01.json
        match_02.json
        match_03.json
        match_04.json
```

Then commit them:

```
git add data
git commit -m "Add Week 2 data: bad teams and the first four match files"
```

## About the match files

Each file is one complete PSL 2026 match as Cricsheet publishes it: the match
details, then every innings, over and delivery. The files are named by match
number; Cricsheet names them by its own match id.

## Data source

Match data from [Cricsheet](https://cricsheet.org), used under the Open Data
Commons Attribution License. Credit Cricsheet in your README.
