# -*- coding: utf-8 -*-
"""Build the 'Activities For The Test' page for Murilo (7th grade, 12 y/o)."""

PAGE = "43032ffa5828805c855fe8b774f068cb"

IMGS = {
    "hero": "43032ffa-5828-8107-aa13-00b27af7cdf1",
    "arrival": "43032ffa-5828-81c4-966b-00b2e7d58b4e",
    "rival": "43032ffa-5828-8141-b915-00b296038d55",
}

MEMORY_EMBED = "43032ffa-5828-813e-bf38-00b221b0161e"
BATTLE_EMBED = "43032ffa-5828-8173-8c78-00b2a95f7c84"

GAME_HUB = "https://chrisprofessora1-pixel.github.io/pokemon-participle-games/"
GAME_MEMORY = GAME_HUB + "memory/"
GAME_BATTLE = GAME_HUB + "battle/"


def rt(text, bold=False, color=None, underline=False, italic=False, link=None):
    t = {"content": text}
    if link:
        t["link"] = {"url": link}
    return {
        "type": "text",
        "text": t,
        "annotations": {
            "bold": bold,
            "italic": italic,
            "strikethrough": False,
            "underline": underline,
            "code": False,
            "color": color or "default",
        },
    }


def rich(*parts):
    return [rt(p) if isinstance(p, str) else p for p in parts]


def gap():
    # six non-breaking spaces, blue, bold, underlined: a clean writing line
    return rt("\u00a0" * 6, bold=True, color="blue", underline=True)


def p(parts, color="default"):
    return {
        "object": "block",
        "type": "paragraph",
        "paragraph": {"rich_text": rich(*parts), "color": color},
    }


def h2(text, color):
    return {
        "object": "block",
        "type": "heading_2",
        "heading_2": {"rich_text": rich(rt(text)), "color": color},
    }


def callout(parts, icon="💡", color="gray_background"):
    return {
        "object": "block",
        "type": "callout",
        "callout": {
            "rich_text": rich(*parts),
            "icon": {"type": "emoji", "emoji": icon},
            "color": color,
        },
    }


def table(rows):
    children = []
    for r in rows:
        cells = [c if isinstance(c, list) else [rt(c)] for c in r]
        children.append(
            {
                "object": "block",
                "type": "table_row",
                "table_row": {"cells": cells},
            }
        )
    return {
        "object": "block",
        "type": "table",
        "table": {
            "table_width": len(rows[0]),
            "has_column_header": True,
            "has_row_header": False,
            "children": children,
        },
    }


def columns(left_blocks, right_blocks, left_ratio=None):
    left = {
        "object": "block",
        "type": "column",
        "column": {"children": left_blocks},
    }
    right = {
        "object": "block",
        "type": "column",
        "column": {"children": right_blocks},
    }
    return {
        "object": "block",
        "type": "column_list",
        "column_list": {"children": [left, right]},
    }


def image(upload_id, caption=""):
    return {
        "object": "block",
        "type": "image",
        "image": {
            "type": "file_upload",
            "file_upload": {"id": upload_id},
            "caption": [rt(caption)] if caption else [],
        },
    }


def embed_file(upload_id):
    return {
        "object": "block",
        "type": "embed",
        "embed": {"file_upload": {"id": upload_id}},
    }


def embed_url(url):
    return {"object": "block", "type": "embed", "embed": {"url": url}}


def numbered(items, start=1):
    out = []
    for i, parts in enumerate(items, start):
        if not isinstance(parts, (list, tuple)):
            parts = [parts]
        out.append(p([rt(f"{i}. ", bold=True)] + rich(*parts)))
    return out


def build():
    B = []

    # ---------------------------------------------------------------- EX 1
    B.append(h2("🧲 EXERCISE 1 — Past Participle Match", "purple"))
    B.append(callout(["Match each verb with its past participle. Write the letter in the middle column."]))
    rows = [
        ["Verb", "Answer", "Past Participle (not in order)"],
        ["1. be", [gap()], "a. written"],
        ["2. do", [gap()], "b. been"],
        ["3. eat", [gap()], "c. caught"],
        ["4. go", [gap()], "d. done"],
        ["5. see", [gap()], "e. seen"],
        ["6. take", [gap()], "f. won"],
        ["7. win", [gap()], "g. eaten"],
        ["8. write", [gap()], "h. chosen"],
        ["9. choose", [gap()], "i. gone"],
        ["10. catch", [gap()], "j. taken"],
    ]
    B.append(table(rows))

    # ---------------------------------------------------------------- EX 2
    B.append(h2("📚 EXERCISE 2 — Present Perfect: Trainer's Log", "yellow"))
    B.append(callout(["Complete each sentence with the present perfect. Use the verb in parentheses."]))
    B += numbered([
        ["My trainer ", gap(), " three badges this month. (win)"],
        ["I ", gap(), " that creature before. (see)"],
        ["He ", gap(), " all the berries already. (eat)"],
        ["They ", gap(), " to the arena, so the room is empty. (go)"],
        ["She ", gap(), " her battle plan already. (write)"],
        ["We ", gap(), " friends since the first day. (be)"],
        ["I ", gap(), " a new partner. (just / catch)"],
        ["My friends ", gap(), " their starters already. (choose)"],
    ])

    # ---------------------------------------------------------------- EX 3
    B.append(h2("🏆 EXERCISE 3 — Comparative & Superlative", "pink"))
    B.append(callout(["Complete each sentence with the comparative or superlative form of the adjective in parentheses."]))
    B += numbered([
        ["This arena is ", gap(), " than my school gym. (big)"],
        ["My new creature is ", gap(), " than my old one. (fast)"],
        ["Charizard is the ", gap(), " fire creature in the region. (strong)"],
        ["My new team is ", gap(), " than my old team. (good)"],
        ["This is the ", gap(), " battle of the season. (bad)"],
        ["The rock creature is ", gap(), " than it looks. (heavy)"],
        ["Mewtwo is the ", gap(), " creature in the game. (powerful)"],
        ["The blue team is ", gap(), " than the red team. (popular)"],
    ])

    # ---------------------------------------------------------------- EX 4
    B.append(h2("🛡️ EXERCISE 4 — Rules of the Arena", "blue"))
    B.append(callout(["Complete each sentence with the correct option."]))
    B.append(callout([
        rt("should", bold=True), rt(" · "),
        rt("shouldn't", bold=True), rt(" · "),
        rt("must", bold=True), rt(" · "),
        rt("mustn't", bold=True),
    ], icon="📦", color="blue_background"))
    B += numbered([
        ["You ", gap(), " feed your creature before a battle. It is a gym rule."],
        ["You ", gap(), " use a potion now. Your creature looks tired."],
        ["Trainers ", gap(), " leave the arena during a match. It is forbidden."],
        ["You ", gap(), " shout at your creature. It only makes it nervous."],
        ["You ", gap(), " take two creatures into the final. The rules say only one."],
        ["I think you ", gap(), " rest before the next round."],
        ["Every trainer ", gap(), " carry a badge case. It is the law of the league."],
        ["You ", gap(), " stay up late the night before a test."],
    ])

    # ---------------------------------------------------------------- EX 5
    B.append(h2("🔮 EXERCISE 5 — Predictions: Going to or Will", "orange"))
    B.append(callout(["Complete each prediction with be going to or will and the verb in parentheses."]))
    B += numbered([
        ["Look at those clouds! It ", gap(), " before the final. (rain)"],
        ["I think the blue team ", gap(), " the tournament. (win)"],
        ["We ", gap(), " the new gym tomorrow. We have tickets. (visit)"],
        ["Maybe she ", gap(), " the champion one day. (become)"],
        ["Watch out! That rock ", gap(), ". (fall)"],
        ["I think our team ", gap(), " better next season. (play)"],
        ["My brother ", gap(), " his training next week. He already has a plan. (start)"],
        ["I'm sure you ", gap(), " a rare creature in that forest. (find)"],
    ])

    # ---------------------------------------------------------------- EX 6
    B.append(h2("⏳ EXERCISE 6 — Past Simple: Last Tournament", "red"))
    B.append(callout(["Complete each sentence with the past simple of the verb in parentheses."]))
    B += numbered([
        ["Yesterday we ", gap(), " to the arena. (walk)"],
        ["I ", gap(), " a golden creature near the river. (see)"],
        ["She ", gap(), " to fight the last round. (not / want)"],
        ["They ", gap(), " the cup in 2024. (win)"],
        ["Where ", gap(), " that badge? (you / find)"],
        ["He ", gap(), " his first creature to the lab. (take)"],
        ["We ", gap(), " time to say goodbye. (not / have)"],
        ["The champion ", gap(), " a short speech last night. (give)"],
    ])

    # ---------------------------------------------------------------- EX 7
    B.append(h2("📖 EXERCISE 7 — Reading: The Tournament in Verdant City", "green"))
    B.append(callout(["Read the text. Write T (true) or F (false) for each sentence."]))

    B.append(image(IMGS["arrival"], "Verdant City on tournament day"))

    text_blocks = [
        p(["Last month, a young trainer named Leo went to Verdant City for his first big tournament. "
           "He left home at six in the morning and arrived with only one creature, a small fire fox called Ember. "
           "Most trainers had three or four creatures, so Leo was nervous."]),
        p(["In the first round, he fought a boy with a huge water turtle. Ember was faster than the turtle, "
           "but the turtle was heavier and stronger. Leo almost lost, but he remembered his grandfather's advice: "
           "\u201cSpeed wins battles, but patience wins tournaments.\u201d He waited, and when the turtle was tired, "
           "Ember won the match."]),
        p(["Leo did not win the tournament. He finished in third place, but he learned something more important: "
           "a good trainer must listen, and a good listener should never give up. This year he has trained every day, "
           "and he has already caught two new friends."]),
    ]

    tf_items = [
        "Leo went to Verdant City for his first big tournament. ➡ T / F",
        "He arrived with three creatures. ➡ T / F",
        "Ember was slower than the water turtle. ➡ T / F",
        "Leo waited until the turtle was tired. ➡ T / F",
        "Leo won the tournament. ➡ T / F",
        "This year Leo has caught two new creatures. ➡ T / F",
    ]
    tf_blocks = []
    for i, item in enumerate(tf_items, 1):
        statement, cue = item.rsplit(" ➡ ", 1)
        tf_blocks.append(p([rt(f"{i}. ", bold=True), rt(statement), rt("  ➡  "), rt(cue, bold=True)]))

    B.append(columns(text_blocks, tf_blocks))

    # ---------------------------------------------------------------- EX 8
    B.append(h2("🕵️ EXERCISE 8 — Find the Mistake", "brown"))
    B.append(callout(["Each sentence has one mistake. Write the correction after ➡."]))
    mistakes = [
        "I have saw that creature before.",
        "My team is more strong than yours.",
        "She didn't went to the arena yesterday.",
        "You mustn't to touch a wild creature.",
        "They is going to win the final.",
        "This is the most easy badge in the league.",
    ]
    for i, s in enumerate(mistakes, 1):
        B.append(p([rt(f"{i}. ", bold=True), rt(s), rt("  ➡  "), gap()]))

    # ---------------------------------------------------------------- EX 9
    B.append(h2("🔁 EXERCISE 9 — Present Perfect: Never & Ever", "pink"))
    B.append(callout(["Complete each sentence with have or has, never or ever, and the verb in parentheses."]))
    B += numbered([
        ["I ", gap(), " a shiny creature in this forest. (never / see)"],
        ["This is the best battle I ", gap(), " in my life. (ever / see)"],
        ["He ", gap(), " a battle with his best creature. (never / lose)"],
        ["That is the strangest creature she ", gap(), " in the forest. (ever / catch)"],
        ["They ", gap(), " the Indigo Plateau. (never / visit)"],
        ["It is the best strategy we ", gap(), " in a final. (ever / use)"],
        ["My brother ", gap(), " a legendary creature. (never / catch)"],
        ["That is the fastest creature they ", gap(), " in the academy. (ever / train)"],
    ])

    # ---------------------------------------------------------------- GAMES
    B.append(h2("🎮 GAME ZONE — Past Participle Arena", "purple"))
    B.append(callout([
        rt("Two quick games to train the participles from Exercise 1. "),
        rt("Play the memory game first, then the battle. "),
        rt("If a game looks small, open it in a new tab.", color="gray"),
    ], icon="🎮", color="purple_background"))
    B.append(image(IMGS["hero"], "Past Participle Arena"))
    B.append(embed_file(MEMORY_EMBED))
    if BATTLE_EMBED:
        B.append(embed_file(BATTLE_EMBED))
    else:
        B.append(embed_url(GAME_BATTLE))
    B.append(callout([
        rt("Open in a new tab: "),
        rt("Participle Pairs", bold=True, link=GAME_MEMORY),
        rt(" · "),
        rt("Participle Battle", bold=True, link=GAME_BATTLE),
    ], icon="↗️", color="gray_background"))

    return B
