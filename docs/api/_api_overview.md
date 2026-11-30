```mermaid
flowchart LR
    apiEndpoint["API Endpoint"]
    
    getBattle("GET /battle/{id}<br>Get Battle")
    createBattle(POST /battle<br>Create Battle)
    getPair("GET /battle/{id}/pair<br>Get Pair")
    makeChoice("POST /battle/{id}/choice<br>Make Choice")
    getRating("GET /battle/{id}/rating<br>Get Rating")

    battleResponse[/Response:<br>Battle + Pool/]
    pairResponse[/Response:<br>Character Pair/]
    choiceResponse[/Response:<br>void/]
    ratingResponse[/Response:<br>Rating/]

    apiEndpoint --> getBattle
    apiEndpoint --> createBattle
    apiEndpoint --> getPair
    apiEndpoint --> makeChoice
    apiEndpoint --> getRating

    getBattle --> battleResponse
    createBattle --> battleResponse
    getPair --> pairResponse
    makeChoice --> choiceResponse
    getRating --> ratingResponse
```
