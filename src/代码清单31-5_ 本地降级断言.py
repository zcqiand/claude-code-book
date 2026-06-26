assert Narrator(client=None).narrate("battle_start", {"hero":"冒险者","enemy":"灰狼"}) \
    == "[scene:battle_start|hero:冒险者|enemy:灰狼]"