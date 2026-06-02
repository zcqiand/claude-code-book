
{
    "start_room": "village_square",
    "rooms": [
        {
            "id": "village_square",
            "name": "村庄广场",
            "description": "阳光洒在石板路上，广场中央有一口古井。",
            "danger_level": 0,
            "exits": {
                "north": "village_inn",
                "east": "forest_entrance"
            },
            "npcs": ["elder"],
            "items": []
        },
        {
            "id": "forest_entrance",
            "name": "森林入口",
            "description": "高大的橡树遮蔽了阳光，空气中弥漫着潮湿的气息。",
            "danger_level": 1,
            "exits": {
                "west": "village_square",
                "north": "forest_deep"
            },
            "npcs": [],
            "items": ["herb"]
        }
    ]
}