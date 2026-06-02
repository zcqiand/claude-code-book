
{
    "tree_id": "blacksmith",
    "nodes": [
        {
            "id": "root",
            "speaker": "铁匠格雷格",
            "text": "有什么需要打造的？我这里的武器都是上等货。",
            "choices": [
                {"text": "看看商品", "next_node": "shop"},
                {"text": "打听消息", "next_node": "rumor"},
                {"text": "告辞", "next_node": "bye", "condition": ""}
            ]
        },
        {
            "id": "shop",
            "speaker": "铁匠格雷格",
            "text": "这把铁剑怎么样？打半价给你。",
            "choices": [
                {"text": "买下铁剑（50金币）", "next_node": "buy_sword"},
                {"text": "算了，太贵了", "next_node": "root"}
            ],
            "action": ""
        },
        {
            "id": "buy_sword",
            "speaker": "铁匠格雷格",
            "text": "好眼光！这把剑会好好为你效劳的。",
            "choices": [],
            "action": "give_item:iron_sword",
            "is_end": true
        },
        {
            "id": "rumor",
            "speaker": "铁匠格雷格",
            "text": "最近森林里不太平，听说有哥布林在活动。",
            "choices": [
                {"text": "知道了，谢谢", "next_node": "root"}
            ]
        },
        {
            "id": "bye",
            "speaker": "铁匠格雷格",
            "text": "慢走，下次再来！",
            "choices": [],
            "is_end": true
        }
    ]
}